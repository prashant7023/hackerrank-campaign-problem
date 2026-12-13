"""Evidence retrieval + metric computation + default allocation for one request.

All cutoff logic lives here: a record is visible only if reported_on <= as_of; a visible record with a NULL
count/numerator (it carries settles_on) is pending. Metrics are computed from visible records only.
"""
from __future__ import annotations

import re

ID_RE = re.compile(r"\b(?:delivery|ad|scope|ab-test|outcome-report|secondary-report|ad-limit|video-segment)_\d+\b")


def _f(x):
    try:
        return float(x) if x not in (None, "") else None
    except ValueError:
        return None


def _latest(rows: list[dict], as_of: str) -> dict | None:
    vis = [r for r in rows if r["reported_on"] <= as_of]
    return max(vis, key=lambda r: (r["reported_on"], r.get("report_id", ""))) if vis else None


def case_header(req: dict) -> dict:
    return {
        "case_id": req["case_id"], "campaign_id": req["campaign_id"], "as_of": req["as_of"],
        "decision_deadline": req["decision_deadline"], "budget_usd": _f(req["budget_usd"]) or 0.0,
        "objective": req["objective"], "success_event": req["success_event"],
        "outcome_value_usd": _f(req.get("outcome_value_usd")), "incentive_cost_usd": _f(req.get("incentive_cost_usd")),
        "secondary_metric": req["secondary_metric"], "operator": req["secondary_operator"],
        "limit": _f(req["secondary_limit_pct"]),
    }


def delivery_evidence(store, d: dict, case: dict) -> dict:
    """Outcome + secondary evidence for one delivery at the cutoff."""
    as_of = case["as_of"]
    outs = store.get_outcome_reports(d["delivery_id"])
    secs = store.get_secondary_reports(d["delivery_id"])
    main = _latest([r for r in outs if r["event"] == case["success_event"]], as_of)
    funnel = {}
    for ev in sorted({r["event"] for r in outs if r["event"] != case["success_event"]}):
        r = _latest([o for o in outs if o["event"] == ev], as_of)
        if r:
            funnel[ev] = {"count": r["count"], "report_id": r["report_id"], "reported_on": r["reported_on"],
                          "settles_on": r["settles_on"], "stage": r["stage"],
                          "definition": r["measurement_definition"]}
    sec = _latest([r for r in secs if r["metric"] == case["secondary_metric"]], as_of)
    other_secs = {}
    for m in sorted({r["metric"] for r in secs if r["metric"] != case["secondary_metric"]}):
        r = _latest([s for s in secs if s["metric"] == m], as_of)
        if r:
            other_secs[m] = {k: r[k] for k in ("report_id", "numerator", "denominator", "window_days",
                                                "reported_on", "settles_on")}
    future = [r["report_id"] for r in outs + secs if r["reported_on"] > as_of]
    return {
        "delivery_id": d["delivery_id"], "ad_id": d["ad_id"], "scope_id": d["scope_id"],
        "delivery_date": d["delivery_date"], "impressions": d["impressions"], "clicks": d["clicks"],
        "interactions": d["interactions"], "video_starts": d["video_starts"], "spend_usd": d["spend_usd"],
        "outcome": None if not main else {
            "report_id": main["report_id"], "count": main["count"], "reported_on": main["reported_on"],
            "settles_on": main["settles_on"], "definition": main["measurement_definition"]},
        "secondary": None if not sec else {k: sec[k] for k in ("report_id", "numerator", "denominator",
                                                               "window_days", "reported_on", "settles_on")},
        "funnel": funnel, "other_secondary": other_secs,
        "not_yet_published": future,
    }


def _passes(value: float, op: str, limit: float) -> bool:
    return {"<=": value <= limit + 1e-9, "<": value < limit, ">=": value >= limit - 1e-9, ">": value > limit}.get(op, False)


def candidate_metrics(ad_id: str, scope_id: str, devs: list[dict], case: dict, ad_source: str) -> dict:
    spend = sum(d["spend_usd"] for d in devs)
    outcome_ids = [d["outcome"]["report_id"] for d in devs if d["outcome"]]
    counts = [d["outcome"]["count"] if d["outcome"] else None for d in devs]
    if all(c is not None for c in counts) and devs:
        outcomes, p_status = sum(counts), "confirmed"
    elif any(d["outcome"] and d["outcome"]["count"] is None for d in devs):
        outcomes, p_status = None, "pending"
    else:
        outcomes, p_status = None, "unavailable"
    obj = case["objective"]
    pval, unit = None, "USD"
    if outcomes is not None:
        if obj == "cost_per_outcome":
            pval = round(spend / outcomes, 2) if outcomes else None
            if not outcomes:
                p_status = "unavailable"
        elif obj == "net_value":
            v = case["outcome_value_usd"] or 0.0
            inc = case["incentive_cost_usd"] or 0.0
            pval = round(outcomes * (v - inc) - spend, 2)
        else:
            pval, unit = outcomes, "count"
    secs = [d["secondary"] for d in devs]
    num = den = 0
    s_status = "confirmed"
    for s in secs:
        if s is None:
            s_status = "unavailable"
            break
        if s["numerator"] is None:
            s_status = "pending"
            break
        num += s["numerator"]
        den += s["denominator"] or 0
    if s_status == "confirmed" and den == 0:
        s_status = "unavailable"
    sval = round(100 * num / den, 2) if s_status == "confirmed" else None
    meets = _passes(sval, case["operator"], case["limit"]) if sval is not None else None
    settles = [s["settles_on"] for s in secs if s and s["settles_on"]] + \
              [d["outcome"]["settles_on"] for d in devs if d["outcome"] and d["outcome"]["settles_on"]]
    per_dollar = None
    if pval is not None and spend:
        per_dollar = round((outcomes if obj == "max_confirmed_outcomes" else pval) / spend, 4) \
            if obj != "cost_per_outcome" else None
    return {
        "ad_variant_id": ad_id, "scope_id": scope_id, "ad_source": ad_source,
        "delivery_ids": [d["delivery_id"] for d in devs], "spend_usd": round(spend, 2),
        "qualifying_outcomes": outcomes,
        "primary": {"name": obj, "value": pval, "unit": unit, "status": p_status},
        "value_per_dollar": per_dollar,
        "secondary": {"name": case["secondary_metric"], "value": sval, "unit": "percent", "status": s_status,
                      "numerator": num if s_status == "confirmed" else None,
                      "denominator": den if s_status == "confirmed" else None,
                      "operator": case["operator"], "limit": case["limit"], "meets_limit": meets},
        "expected_settlement": sorted(set(settles)) or None,
        "source_ids": outcome_ids + [s["report_id"] for s in secs if s],
    }


def _rank_key(c: dict, obj: str):
    p = c["primary"]["value"]
    if obj == "cost_per_outcome":
        return p
    if obj == "net_value":
        return -(c["value_per_dollar"] or 0)
    return -(c["value_per_dollar"] or 0)


def build_pack(store, req: dict) -> dict:
    case = case_header(req)
    as_of = case["as_of"]
    brief = store.get_brief(case["campaign_id"])
    scope_rows = store.get_case_scopes(case["case_id"])
    scopes = {s["scope_id"]: {**s, "is_case_scope": True} for s in scope_rows}
    known = {case["case_id"], case["campaign_id"], *scopes}
    deliveries = []
    for sid in scopes:
        deliveries += store.get_deliveries(sid)
    mentioned = set(ID_RE.findall(req["question"]))
    for did in sorted(i for i in mentioned if i.startswith("delivery_")):
        d = store.deliveries.get(did)
        if d and d not in deliveries:
            deliveries.append(d)
    # peer ads of this campaign: benchmark evidence only
    peer_ads = store.peer_ads(case["campaign_id"])
    peer_ids = {a["ad_id"] for a in peer_ads}
    for d in store.t["delivery_report"]:
        if d["ad_id"] in peer_ids and d not in deliveries:
            deliveries.append(d)
    deliveries = [d for d in deliveries if d["delivery_date"] <= as_of]
    for d in deliveries:
        if d["scope_id"] not in scopes and d["scope_id"] in store.scopes:
            scopes[d["scope_id"]] = {**store.scopes[d["scope_id"]], "is_case_scope": False}
            known.add(d["scope_id"])

    devs = [delivery_evidence(store, d, case) for d in deliveries]
    ads = {}
    for d in devs:
        a = store.get_ad(d["ad_id"])
        if a:
            ads[a["ad_id"]] = {k: a[k] for k in ("ad_id", "brand", "ad_source", "ad_copy", "cta", "media_path")}
            ads[a["ad_id"]]["media_type"] = ("video" if a["media_path"].endswith(".mp4")
                                             else "image" if a["media_path"] else "text only")
    known |= set(ads)

    groups: dict[tuple, list] = {}
    for d in devs:
        groups.setdefault((d["ad_id"], d["scope_id"]), []).append(d)
        known.add(d["delivery_id"])
        for r in ([d["outcome"]] if d["outcome"] else []) + ([d["secondary"]] if d["secondary"] else []):
            known.add(r["report_id"])
        for f in list(d["funnel"].values()) + list(d["other_secondary"].values()):
            known.add(f["report_id"])

    candidates = []
    for (ad_id, sid), ds in sorted(groups.items()):
        src = ads.get(ad_id, {}).get("ad_source", "peer")
        c = candidate_metrics(ad_id, sid, ds, case, src)
        s = scopes.get(sid, {})
        # Limits are a sequence (provisional -> updated approval -> next release). The governing one is the latest
        # limit already in effect at as_of; a published limit that takes effect later cannot back today's booking.
        lims = [l for l in store.get_ad_limits(sid, ad_id) if l["reported_on"] <= as_of]
        in_force = [l for l in lims if l["effective_on"] <= as_of]
        lim = max(in_force, key=lambda l: (l["effective_on"], l["reported_on"], l["limit_id"])) if in_force else None
        caps = []
        if s.get("max_spend_usd") is not None:
            caps.append((s["max_spend_usd"], sid))
        c["ad_limits"] = [{**{k: l[k] for k in ("limit_id", "max_spend_usd", "remaining_capacity", "effective_on",
                                                 "reported_on", "reason")},
                           "governing": bool(lim and l["limit_id"] == lim["limit_id"]),
                           "in_effect_at_as_of": l["effective_on"] <= as_of} for l in lims]
        for l in lims:
            known.add(l["limit_id"])
        if lim:
            if lim["max_spend_usd"] is not None:
                caps.append((lim["max_spend_usd"], lim["limit_id"]))
            if lim["remaining_capacity"] is not None and c["primary"]["status"] == "confirmed" \
                    and case["objective"] == "cost_per_outcome" and c["primary"]["value"]:
                caps.append((round(lim["remaining_capacity"] * c["primary"]["value"], 2), lim["limit_id"] + " capacity"))
        cap = min(caps) if caps else (None, None)
        c["cap_usd"], c["cap_source"] = cap
        c["eligible_scope"] = bool(s.get("is_case_scope") and s.get("eligible"))
        c["fundable"] = bool(src == "campaign" and c["eligible_scope"] and c["primary"]["status"] == "confirmed"
                             and c["secondary"]["meets_limit"] is True and (c["cap_usd"] is None or c["cap_usd"] > 0)
                             and (case["objective"] != "net_value" or (c["primary"]["value"] or 0) > 0))
        candidates.append(c)

    # completed A/B tests touching these deliveries
    ab = store.get_ab_tests_for_deliveries([d["delivery_id"] for d in devs])
    by_del = {d["delivery_id"]: d for d in devs}
    ab_tests = []
    for cid, rows in ab.items():
        if any(r["reported_on"] > as_of for r in rows):
            continue
        known.add(cid)
        arms = {}
        for r in rows:
            arms.setdefault(r["arm_id"], []).append(r)
            known.add(r["arm_id"])
        ab_tests.append({"comparison_id": cid, "reported_on": rows[0]["reported_on"], "arms": [
            {"arm_id": aid, "delivery_ids": [r["delivery_id"] for r in rs], "assignment": rs[0]["assignment_method"],
             "changed_element": rs[0]["changed_element"], "held_fixed": rs[0]["held_fixed"],
             "ads": sorted({by_del[r["delivery_id"]]["ad_id"] for r in rs if r["delivery_id"] in by_del})}
            for aid, rs in sorted(arms.items())]})

    video_segments: dict[str, list] = {}
    for d in devs:
        segs = [s for s in store.get_video_segments(d["delivery_id"]) if s["reported_on"] <= as_of]
        for s in segs:
            known.add(s["segment_report_id"])
            video_segments.setdefault(d["ad_id"], []).append({**s, "window": f"{s['segment_start_ms']}-{s['segment_end_ms']}ms"})

    # default allocation: best fundable candidate per eligible scope, scopes in order of their best metric
    obj = case["objective"]
    left = case["budget_usd"]
    # Greedy over (ad, scope) pairs, best first; each pair is bounded by its own cap and the scope's remaining room,
    # so when the best ad hits an ad-level cap the next-best passing ad can use the rest of that scope.
    scope_left = {sid: s.get("max_spend_usd") for sid, s in scopes.items()}
    default = []
    for c in sorted((c for c in candidates if c["fundable"]), key=lambda c: _rank_key(c, obj)):
        room = [left]
        if c["cap_usd"] is not None:
            room.append(c["cap_usd"])
        if scope_left.get(c["scope_id"]) is not None:
            room.append(scope_left[c["scope_id"]])
        amt = round(min(room), 2)
        if amt > 0:
            default.append({"ad_variant_id": c["ad_variant_id"], "scope_id": c["scope_id"], "allocation_usd": amt})
            left -= amt
            if scope_left.get(c["scope_id"]) is not None:
                scope_left[c["scope_id"]] -= amt

    # Decision metrics: client ads in eligible case scopes, in delivery order (matches the worked samples).
    first_dev = {}
    for d in devs:
        k = (d["ad_id"], d["scope_id"])
        key = (d["delivery_date"], int(d["delivery_id"].split("_")[-1]))
        first_dev[k] = min(first_dev.get(k, key), key)
    client_cands = sorted((c for c in candidates if c["ad_source"] == "campaign" and c["eligible_scope"]),
                          key=lambda c: first_dev[(c["ad_variant_id"], c["scope_id"])])
    decision_metrics = [{
        "ad_variant_id": c["ad_variant_id"], "scope": {"scope_id": c["scope_id"]},
        "spend_usd": c["spend_usd"], "qualifying_outcomes": c["qualifying_outcomes"],
        "primary": c["primary"],
        "secondary": {k: c["secondary"][k] for k in ("name", "value", "unit", "numerator", "denominator", "status",
                                                     "operator", "limit", "meets_limit")},
    } for c in client_cands]
    base_refs = [{"source_id": case["case_id"], "detail": f"${case['budget_usd']:g} budget, objective "
                  f"{obj}, {case['secondary_metric']} {case['operator']} {case['limit']:g}%, cutoff {as_of}"}]
    for sid, s in scopes.items():
        if s.get("is_case_scope"):
            base_refs.append({"source_id": sid, "detail": f"{s.get('region') or s['country']} {s['channel']} "
                              f"{'eligible' if s['eligible'] else 'not eligible'}, cap "
                              f"{'none' if s['max_spend_usd'] is None else '$%g' % s['max_spend_usd']}"})
    return {
        "case": case, "brief_text": brief["text"], "brief_file": brief["file"],
        "scopes": scopes, "ads": ads, "deliveries": devs, "candidates": candidates,
        "ab_tests": ab_tests, "video_segments": video_segments,
        "ids_mentioned_in_request": sorted(mentioned),
        "default_allocation": default,
        "default_unallocated_usd": round(left, 2),
        "decision_metrics": decision_metrics, "base_refs": base_refs, "known_ids": known,
    }
