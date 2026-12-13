"""Build the three upload artifacts at the repo root (not part of code.zip).

    python make_submission.py code                       # -> code.zip (from a clean submission-stage/)
    python make_submission.py transcript --session <id>  # -> agent-trace.zip + chat_transcript.zip

Run `transcript` after closing the Claude Code session so its JSONL is complete. Staged trace copies have the
participant's email address redacted.
"""
from __future__ import annotations

import os
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CODE = ROOT / "code"
SKIP_DIRS = {"__pycache__", "llm_cache", "frames", ".venv", "venv", "node_modules"}
EMAIL_RE = re.compile(rb"[A-Za-z0-9._%+-]+@(?!anthropic\.com)[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def zip_dir(src: Path, dest: Path):
    if dest.exists():
        dest.unlink()
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(src.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(src).as_posix())


def build_code():
    stage = ROOT / "submission-stage"
    shutil.rmtree(stage, ignore_errors=True)
    stage.mkdir()
    for p in CODE.rglob("*"):
        rel = p.relative_to(CODE)
        if any(part in SKIP_DIRS for part in rel.parts) or p.is_dir():
            continue
        # keep only the scored run's traces and usage file from runs/
        if rel.parts[0] == "runs" and not (rel.as_posix().startswith("runs/traces/output/")
                                           or rel.name in ("output_usage.json", "full_run.log")):
            continue
        dst = stage / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, dst)
    leaks = [f for f in stage.rglob("*") if f.is_file() and f.suffix in (".py", ".md", ".json", ".txt", ".log")
             and re.search(rb"sk-ant-[A-Za-z0-9]", f.read_bytes())]
    if leaks:
        sys.exit(f"refusing to package: possible API key in {leaks}")
    zip_dir(stage, ROOT / "code.zip")
    with zipfile.ZipFile(ROOT / "code.zip") as z:
        names = z.namelist()
    print(f"code.zip: {len(names)} files; README={'README.md' in names}, main={'main.py' in names}, "
          f"evaluation.md={'evaluation/evaluation.md' in names}, usage={'evaluation/usage_report.md' in names}, "
          f"traces={sum(n.startswith('runs/traces/output/') for n in names)}")


def build_transcript(session_ids: list[str]):
    proj = Path(os.environ["USERPROFILE"] if os.name == "nt" else os.environ["HOME"]) / ".claude" / "projects"
    stage = ROOT / "agent-trace"
    shutil.rmtree(stage, ignore_errors=True)
    out = stage / "claude-code"
    out.mkdir(parents=True)
    for sid in session_ids:
        for src_dir in proj.iterdir():
            f = src_dir / f"{sid}.jsonl"
            if f.exists():
                (out / f.name).write_bytes(EMAIL_RE.sub(b"[redacted-email]", f.read_bytes()))
                sub = src_dir / sid / "subagents"
                if sub.exists():
                    for s in sub.rglob("*"):
                        if s.is_file():
                            d = out / sid / "subagents" / s.relative_to(sub)
                            d.parent.mkdir(parents=True, exist_ok=True)
                            d.write_bytes(EMAIL_RE.sub(b"[redacted-email]", s.read_bytes()))
    zip_dir(stage, ROOT / "agent-trace.zip")
    ct = ROOT / "chat_transcript.zip"
    if ct.exists():
        ct.unlink()
    with zipfile.ZipFile(ct, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(ROOT / "log.txt", "log.txt")
        z.write(ROOT / "agent-trace.zip", "agent-trace.zip")
    with zipfile.ZipFile(ct) as z:
        print("chat_transcript.zip:", z.namelist())
    with zipfile.ZipFile(ROOT / "agent-trace.zip") as z:
        print("agent-trace.zip:", len(z.namelist()), "files")


if __name__ == "__main__":
    if sys.argv[1:2] == ["code"]:
        build_code()
    elif sys.argv[1:2] == ["transcript"]:
        ids = [a for a in sys.argv[2:] if a != "--session"]
        build_transcript(ids)
    else:
        print(__doc__)
