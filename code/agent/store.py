"""Evidence store: read-only access to the kickoff dataset.

Every retrieval goes through a named tool method so the agent trace records
exactly which evidence was pulled for a case (tool name, arguments, row ids).
"""
from __future__ import annotations

import csv
import sqlite3
from collections import defaultdict
from pathlib import Path

TABLES = {
    "case_scopes": "scope_id",
    "delivery_report": "delivery_id",
    "outcome_reports": "report_id",
    "secondary_reports": "report_id",
    "ad_limits": "limit_id",
    "ads": "ad_id",
    "ab_tests": None,
    "video_segment_metrics": "segment_report_id",
}


def _load(db: Path, table: str) -> list[dict]:
    con = sqlite3.connect(db)
    con.row_factory = sqlite3.Row
    rows = [dict(r) for r in con.execute(f'SELECT * FROM "{table}"')]
    con.close()
    return rows


class Store:
    def __init__(self, dataset_dir: str | Path):
        self.root = Path(dataset_dir)
        self.t: dict[str, list[dict]] = {t: _load(self.root / f"{t}.sqlite", t) for t in TABLES}
        self.ads = {a["ad_id"]: a for a in self.t["ads"]}
        self.scopes = {s["scope_id"]: s for s in self.t["case_scopes"]}
        self.deliveries = {d["delivery_id"]: d for d in self.t["delivery_report"]}
        self._by = defaultdict(lambda: defaultdict(list))
        for s in self.t["case_scopes"]:
            self._by["scope_case"][s["case_id"]].append(s)
        for d in self.t["delivery_report"]:
            self._by["deliv_scope"][d["scope_id"]].append(d)
        for name, key in (("outcome_reports", "delivery_id"), ("secondary_reports", "delivery_id"),
                          ("video_segment_metrics", "delivery_id"), ("ab_tests", "delivery_id")):
            for r in self.t[name]:
                self._by[name][r[key]].append(r)
        for r in self.t["ad_limits"]:
            self._by["limits"][(r["scope_id"], r["ad_id"])].append(r)
        self._ab_by_id = defaultdict(list)
        for r in self.t["ab_tests"]:
            self._ab_by_id[r["comparison_id"]].append(r)
        self.briefs = {}
        for p in sorted((self.root / "campaign_briefs").glob("*.md")):
            text = p.read_text(encoding="utf-8")
            for line in text.splitlines():
                if "Campaign ID" in line and "`" in line:
                    self.briefs[line.split("`")[1]] = {"file": p.name, "text": text}
        self.trace: list[dict] | None = None

    # ------------------------------------------------------------------ tracing
    def _log(self, tool: str, args: dict, ids: list[str]):
        if self.trace is not None:
            self.trace.append({"tool": tool, "args": args, "returned_ids": ids})

    # ------------------------------------------------------------------ tools
    @staticmethod
    def read_requests(path: str | Path) -> list[dict]:
        with open(path, encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))

    def get_brief(self, campaign_id: str) -> dict:
        b = self.briefs.get(campaign_id, {"file": None, "text": ""})
        self._log("get_brief", {"campaign_id": campaign_id}, [b["file"]] if b["file"] else [])
        return b

    def get_case_scopes(self, case_id: str) -> list[dict]:
        rows = self._by["scope_case"].get(case_id, [])
        self._log("get_case_scopes", {"case_id": case_id}, [r["scope_id"] for r in rows])
        return rows

    def get_deliveries(self, scope_id: str) -> list[dict]:
        rows = self._by["deliv_scope"].get(scope_id, [])
        self._log("get_deliveries", {"scope_id": scope_id}, [r["delivery_id"] for r in rows])
        return rows

    def get_outcome_reports(self, delivery_id: str) -> list[dict]:
        rows = self._by["outcome_reports"].get(delivery_id, [])
        self._log("get_outcome_reports", {"delivery_id": delivery_id}, [r["report_id"] for r in rows])
        return rows

    def get_secondary_reports(self, delivery_id: str) -> list[dict]:
        rows = self._by["secondary_reports"].get(delivery_id, [])
        self._log("get_secondary_reports", {"delivery_id": delivery_id}, [r["report_id"] for r in rows])
        return rows

    def get_ad_limits(self, scope_id: str, ad_id: str) -> list[dict]:
        rows = self._by["limits"].get((scope_id, ad_id), [])
        self._log("get_ad_limits", {"scope_id": scope_id, "ad_id": ad_id}, [r["limit_id"] for r in rows])
        return rows

    def get_ad(self, ad_id: str) -> dict | None:
        a = self.ads.get(ad_id)
        self._log("get_ad", {"ad_id": ad_id}, [ad_id] if a else [])
        return a

    def get_ab_tests_for_deliveries(self, delivery_ids: list[str]) -> dict[str, list[dict]]:
        """Completed comparisons touching any of the deliveries, with all their arms."""
        comp_ids = sorted({r["comparison_id"] for d in delivery_ids for r in self._by["ab_tests"].get(d, [])})
        out = {c: self._ab_by_id[c] for c in comp_ids}
        self._log("get_ab_tests", {"delivery_ids": len(delivery_ids)}, comp_ids)
        return out

    def get_video_segments(self, delivery_id: str) -> list[dict]:
        rows = sorted(self._by["video_segment_metrics"].get(delivery_id, []), key=lambda r: r["segment_start_ms"])
        self._log("get_video_segments", {"delivery_id": delivery_id}, [r["segment_report_id"] for r in rows])
        return rows

    def peer_ads(self, campaign_id: str) -> list[dict]:
        rows = [a for a in self.t["ads"] if a["campaign_id"] == campaign_id and a["ad_source"] == "peer"]
        self._log("get_peer_ads", {"campaign_id": campaign_id}, [a["ad_id"] for a in rows])
        return rows

    def media_path(self, ad_id: str) -> Path | None:
        a = self.ads.get(ad_id)
        if not a or not a.get("media_path"):
            return None
        p = self.root / a["media_path"]
        return p if p.exists() else None
