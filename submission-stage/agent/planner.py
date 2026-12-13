"""LLM planning step with deterministic verification and one repair round."""
from __future__ import annotations

import json
import re
from pathlib import Path

from . import media
from .llm import LLM, extract_json
from .prompts import PLANNER_SYSTEM, REPAIR_TEMPLATE
from .verify import check_plan, clip_plan

MAX_IMAGES = 8
PEER_HINT = re.compile(r"peer|competitor|benchmark|similar compan|other brand|inspire|idea", re.I)


def select_creatives(req: dict, pack: dict, store, frames_dir: Path) -> tuple[list[Path], list[str]]:
    """Pick the frames/stills the model should see: client creatives first, peers when the request asks."""
    images, labels = [], []
    ads = [a for a in pack["ads"].values() if a["ad_source"] == "campaign"]
    if PEER_HINT.search(req["question"]):
        ads += [a for a in pack["ads"].values() if a["ad_source"] == "peer"][:2]
    for a in ads:
        p = store.media_path(a["ad_id"])
        if not p:
            continue
        if p.suffix.lower() == ".mp4":
            segs = pack["video_segments"].get(a["ad_id"], [])
            if segs:
                times = sorted({(s["segment_start_ms"] + s["segment_end_ms"]) // 2 for s in segs})[:4]
            else:
                dur = media.video_info(p)["duration_ms"] or 8000
                times = [500, dur // 3, 2 * dur // 3]
            for ms, f in media.video_frames(p, times, frames_dir):
                images.append(f)
                labels.append(f"{a['ad_id']} ({a['ad_source']}) video frame at {ms / 1000:.1f}s "
                              f"[{media.fmt_ts(ms)}] of {a['media_path']}")
        else:
            f = media.still(p, frames_dir)
            if f:
                images.append(f)
                labels.append(f"{a['ad_id']} ({a['ad_source']}) image {a['media_path']}")
        if len(images) >= MAX_IMAGES:
            break
    return images[:MAX_IMAGES], labels[:MAX_IMAGES]


def build_user_message(req: dict, pack: dict, labels: list[str]) -> str:
    view = {k: v for k, v in pack.items() if k not in ("known_ids", "scopes_all")}
    parts = [
        "## Request\n" + json.dumps(req, ensure_ascii=False),
        "## Campaign brief\n" + pack["brief_text"],
        "## Evidence pack (records published on or before as_of; computed metrics are exact)\n"
        + json.dumps({k: v for k, v in view.items() if k != "brief_text"}, ensure_ascii=False, default=str),
    ]
    if labels:
        parts.append("## Attached creatives, in order\n" + "\n".join(f"Image {i + 1}: {l}" for i, l in enumerate(labels)))
    parts.append("Return the JSON plan now.")
    return "\n\n".join(parts)


def plan_case(req: dict, pack: dict, store, llm: LLM, *, model: str, effort: str, media_dir: Path,
              use_vision: bool = True) -> tuple[dict, list[dict]]:
    steps = []
    images, labels = (select_creatives(req, pack, store, media_dir) if use_vision else ([], []))
    store._log("inspect_creatives", {"case_id": req["case_id"]}, labels)
    user = build_user_message(req, pack, labels)
    text = llm.complete(model=model, system=PLANNER_SYSTEM, user_text=user, images=images,
                        effort=effort, tag=f"plan:{req['case_id']}")
    try:
        plan = extract_json(text)
    except ValueError:
        plan = {}
    steps.append({"step": "plan", "model": model, "images": labels, "raw_reply_chars": len(text)})
    errs = check_plan(plan, pack) if plan else ["reply was not a JSON object"]
    steps.append({"step": "verify", "errors": errs})
    if errs:
        fix = llm.complete(model=model, system=PLANNER_SYSTEM,
                           user_text=user + "\n\n## Your previous reply\n" + text + "\n\n"
                           + REPAIR_TEMPLATE.format(errors="\n".join(f"- {e}" for e in errs)),
                           images=images, effort=effort, tag=f"repair:{req['case_id']}")
        try:
            plan2 = extract_json(fix)
            errs2 = check_plan(plan2, pack)
            steps.append({"step": "repair", "errors_after": errs2})
            if len(errs2) <= len(errs):
                plan = plan2
        except ValueError:
            steps.append({"step": "repair", "errors_after": ["repair reply was not JSON"]})
    if not plan:  # model unusable: fall back to the deterministic default so the row is still valid
        plan = {"allocations": pack["default_allocation"], "creative_recommendations": [], "comparisons": [],
                "evidence_refs": [], "rationale": pack.get("default_rationale", "")}
        steps.append({"step": "fallback_default"})
    plan, notes = clip_plan(plan, pack)
    steps.append({"step": "clip", "notes": notes})
    return plan, steps
