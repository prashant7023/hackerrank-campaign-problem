"""Creative inspection tools: video frames at given timestamps and resized stills.

Frames are written to a cache dir so the vision model sees exactly the moment a
segment report or a recommendation cites (e.g. 00:03-00:04 -> frame at 3.5s).
"""
from __future__ import annotations

from pathlib import Path

import cv2


def fmt_ts(ms: int) -> str:
    s = int(ms // 1000)
    return f"{s // 60:02d}:{s % 60:02d}"


def video_info(path: Path) -> dict:
    cap = cv2.VideoCapture(str(path))
    fps = cap.get(cv2.CAP_PROP_FPS) or 0
    n = cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0
    cap.release()
    return {"duration_ms": int(1000 * n / fps) if fps else None}


def _save(frame, out: Path, max_side: int = 512) -> Path:
    h, w = frame.shape[:2]
    k = max_side / max(h, w)
    if k < 1:
        frame = cv2.resize(frame, (int(w * k), int(h * k)))
    out.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out), frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
    return out


def video_frames(path: Path, times_ms: list[int], cache_dir: Path) -> list[tuple[int, Path]]:
    """Grab one frame per timestamp. Returns [(ms, jpg_path)] for frames that decoded."""
    cap = cv2.VideoCapture(str(path))
    res = []
    for ms in times_ms:
        out = cache_dir / f"{path.stem}_{ms}.jpg"
        if not out.exists():
            cap.set(cv2.CAP_PROP_POS_MSEC, ms)
            ok, fr = cap.read()
            if not ok:
                continue
            _save(fr, out)
        res.append((ms, out))
    cap.release()
    return res


def still(path: Path, cache_dir: Path) -> Path | None:
    out = cache_dir / f"{path.stem}_still.jpg"
    if out.exists():
        return out
    img = cv2.imread(str(path))
    return _save(img, out) if img is not None else None
