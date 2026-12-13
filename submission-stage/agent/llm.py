"""LLM client with two interchangeable backends, a disk cache and token accounting.

Backend selection (env LLM_BACKEND overrides):
  * "anthropic"  - official Anthropic SDK, used when ANTHROPIC_API_KEY / ANTHROPIC_AUTH_TOKEN is set.
  * "claude_cli" - the local `claude` CLI in headless mode (`claude -p`), with its default system
                   prompt replaced and all built-in tools disabled, so it behaves as a plain model call.
Responses are cached on disk keyed by (model, system, messages) so reruns are reproducible and free.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import shutil
import subprocess
import threading
import time
from pathlib import Path

# USD per 1M tokens (Anthropic list prices): input, output, cache write (5m), cache read
PRICES = {
    "claude-opus-5-5": (4.00, 20.00, 5.00, 0.20),
    "claude-sonnet-5-5": (2.00, 10.00, 2.50, 0.10),
    "claude-haiku-5-5": (0.10, 0.50, 0.125, 0.01),
    "claude-fable-5-2": (8.00, 40.00, 10.00, 0.20),
}


class Usage:
    def __init__(self):
        self.lock = threading.Lock()
        self.by_model: dict[str, dict] = {}

    def add(self, model: str, inp: int, out: int, cw: int = 0, cr: int = 0, cached: bool = False):
        with self.lock:
            m = self.by_model.setdefault(model, {"calls": 0, "cache_hits": 0, "input_tokens": 0, "output_tokens": 0,
                                                 "cache_write_tokens": 0, "cache_read_tokens": 0})
            m["calls"] += 1
            m["cache_hits"] += int(cached)
            m["input_tokens"] += inp
            m["output_tokens"] += out
            m["cache_write_tokens"] += cw
            m["cache_read_tokens"] += cr

    @staticmethod
    def cost(model: str, m: dict) -> float:
        pi, po, pw, pr = PRICES.get(model, (0, 0, 0, 0))
        return (m["input_tokens"] * pi + m["output_tokens"] * po + m["cache_write_tokens"] * pw
                + m["cache_read_tokens"] * pr) / 1e6


def _image_block(path: Path) -> dict:
    data = base64.standard_b64encode(path.read_bytes()).decode()
    mt = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return {"type": "image", "source": {"type": "base64", "media_type": mt, "data": data}}


def extract_json(text: str):
    """Parse the first JSON object/array in a model reply (tolerates ```json fences)."""
    t = text.strip()
    if t.startswith("```"):
        t = t.split("\n", 1)[1].rsplit("```", 1)[0]
    for opener, closer in (("{", "}"), ("[", "]")):
        i, j = t.find(opener), t.rfind(closer)
        if i != -1 and j > i:
            try:
                return json.loads(t[i:j + 1])
            except json.JSONDecodeError:
                continue
    raise ValueError("no JSON in model reply: " + text[:300])


class LLM:
    def __init__(self, cache_dir: str | Path, usage: Usage | None = None, backend: str | None = None):
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.usage = usage or Usage()
        has_key = bool(os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN"))
        self.backend = backend or os.environ.get("LLM_BACKEND") or ("anthropic" if has_key else "claude_cli")
        self._client = None
        if self.backend == "anthropic":
            import anthropic
            self._client = anthropic.Anthropic(max_retries=4)
        elif not shutil.which("claude"):
            raise RuntimeError("No ANTHROPIC_API_KEY and no `claude` CLI on PATH: cannot reach a model.")

    # ------------------------------------------------------------------
    def complete(self, *, model: str, system: str, user_text: str, images: list[Path] | None = None,
                 max_tokens: int = 8000, effort: str = "medium", tag: str = "") -> str:
        images = images or []
        key_src = json.dumps({"m": model, "s": system, "u": user_text, "e": effort,
                              "i": [hashlib.sha1(p.read_bytes()).hexdigest() for p in images]}, sort_keys=True)
        key = hashlib.sha256(key_src.encode()).hexdigest()[:32]
        cpath = self.cache_dir / f"{key}.json"
        if cpath.exists():
            rec = json.loads(cpath.read_text(encoding="utf-8"))
            u = rec["usage"]
            self.usage.add(model, u["input"], u["output"], u.get("cw", 0), u.get("cr", 0), cached=True)
            return rec["text"]
        content = [_image_block(p) for p in images] + [{"type": "text", "text": user_text}]
        for attempt in range(4):
            try:
                text, u = (self._call_sdk if self.backend == "anthropic" else self._call_cli)(
                    model, system, content, max_tokens, effort)
                break
            except Exception as e:  # noqa: BLE001 - retry transient backend failures, then surface
                if attempt == 3:
                    raise
                time.sleep(3 * (attempt + 1))
        self.usage.add(model, u["input"], u["output"], u.get("cw", 0), u.get("cr", 0))
        cpath.write_text(json.dumps({"tag": tag, "model": model, "text": text, "usage": u}), encoding="utf-8")
        return text

    def _call_sdk(self, model, system, content, max_tokens, effort):
        resp = self._client.messages.create(
            model=model, max_tokens=max_tokens, system=system,
            output_config={"effort": effort},
            messages=[{"role": "user", "content": content}],
        )
        if resp.stop_reason == "refusal":
            raise RuntimeError("model refused")
        text = "".join(b.text for b in resp.content if b.type == "text")
        u = resp.usage
        return text, {"input": u.input_tokens, "output": u.output_tokens,
                      "cw": u.cache_creation_input_tokens or 0, "cr": u.cache_read_input_tokens or 0}

    def _call_cli(self, model, system, content, max_tokens, effort):
        msg = {"type": "user", "message": {"role": "user", "content": content}}
        cmd = ["claude", "-p", "--output-format", "stream-json", "--verbose", "--input-format", "stream-json",
               "--model", model, "--system-prompt", system, "--tools", "", "--setting-sources", "",
               "--strict-mcp-config", "--no-session-persistence"]
        env = dict(os.environ, CLAUDE_CODE_EFFORT_LEVEL=effort)
        p = subprocess.run(cmd, input=json.dumps(msg) + "\n", capture_output=True, text=True,
                           encoding="utf-8", timeout=600, env=env, cwd=str(self.cache_dir))
        if p.returncode != 0:
            raise RuntimeError(f"claude CLI failed: {p.stderr[:400]} {p.stdout[:400]}")
        out = None  # the final stream event of type "result" carries the reply and usage
        for line in reversed(p.stdout.strip().splitlines()):
            try:
                ev = json.loads(line)
            except json.JSONDecodeError:
                continue
            if ev.get("type") == "result":
                out = ev
                break
        if not out or out.get("is_error"):
            raise RuntimeError(f"claude CLI error: {p.stdout[:400]}")
        u = out.get("usage", {})
        return out.get("result", ""), {"input": u.get("input_tokens", 0), "output": u.get("output_tokens", 0),
                                       "cw": u.get("cache_creation_input_tokens", 0),
                                       "cr": u.get("cache_read_input_tokens", 0)}
