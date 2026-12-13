"""Deterministic checks on a model plan, plus a last-resort repair (clip) so no output breaks hard limits."""
from __future__ import annotations

EPS = 0.005


def check_plan(plan: dict, pack: dict) -> list[str]:
    errs: list[str] = []
    budget = pack["case"]["budget_usd"]
    cands = {(c["ad_variant_id"], c["scope_id"]): c for c in pack["candidates"]}
    scopes = pack["scopes"]
    allocs = plan.get("allocations") or []
    total = 0.0
    per_scope: dict[str, float] = {}
    seen = set()
    for a in allocs:
        ad, sc, amt = a.get("ad_variant_id"), a.get("scope_id"), a.get("allocation_usd")
        if not isinstance(amt, (int, float)) or amt <= 0:
            errs.append(f"allocation {ad}/{sc} has non-positive or non-numeric amount {amt!r}")
            continue
        if (ad, sc) in seen:
            errs.append(f"duplicate allocation row for {ad}/{sc}")
        seen.add((ad, sc))
        total += amt
        per_scope[sc] = per_scope.get(sc, 0) + amt
        s = scopes.get(sc)
        if not s or not s.get("is_case_scope"):
            errs.append(f"{sc} is not a client scope of this case")
            continue
        if not s.get("eligible"):
            errs.append(f"{sc} is not eligible")
        c = cands.get((ad, sc))
        if not c:
            errs.append(f"{ad} has no delivery evidence in {sc}; it is not a candidate there")
            continue
        if c.get("ad_source") != "campaign":
            errs.append(f"{ad} is a peer ad and cannot be funded")
        if c.get("cap_usd") is not None and amt > c["cap_usd"] + EPS:
            errs.append(f"{ad}/{sc} allocation {amt} exceeds its cap {c['cap_usd']} ({c.get('cap_source')})")
        sec = c.get("secondary") or {}
        if sec.get("meets_limit") is False:
            errs.append(f"{ad}/{sc} fails the secondary limit ({sec.get('value')} vs {sec.get('limit')})")
        if sec.get("meets_limit") is None or (c.get("primary") or {}).get("status") not in ("confirmed",):
            errs.append(f"{ad}/{sc} has pending/unavailable evidence at as_of; it cannot back spend today")
    for sc, amt in per_scope.items():
        cap = (scopes.get(sc) or {}).get("max_spend_usd")
        if cap is not None and amt > cap + EPS:
            errs.append(f"total allocation in {sc} is {amt}, above the scope cap {cap}")
    if total > budget + EPS:
        errs.append(f"allocations total {total} exceed the budget {budget}")
    known = pack["known_ids"]
    for r in plan.get("evidence_refs") or []:
        sid = r.get("source_id")
        if sid not in known:
            errs.append(f"evidence_refs cites unknown or out-of-cutoff id {sid!r}")
    for cmp in plan.get("comparisons") or []:
        if cmp.get("status") == "analyzed" and cmp.get("comparison_id") not in known:
            errs.append(f"analyzed comparison {cmp.get('comparison_id')!r} is not a completed test visible at as_of")
        for k in ("arms", "varied", "held_fixed"):
            if not isinstance(cmp.get(k), list):
                errs.append(f"comparison {cmp.get('comparison_id')} field {k} must be a list of strings")
    return errs


def clip_plan(plan: dict, pack: dict) -> tuple[dict, list[str]]:
    """Drop or shrink allocations that still break hard limits after repair. Returns (plan, notes)."""
    notes = []
    budget = pack["case"]["budget_usd"]
    cands = {(c["ad_variant_id"], c["scope_id"]): c for c in pack["candidates"]}
    scope_left = {k: v.get("max_spend_usd") for k, v in pack["scopes"].items()}
    left = budget
    kept = []
    for a in plan.get("allocations") or []:
        ad, sc, amt = a.get("ad_variant_id"), a.get("scope_id"), a.get("allocation_usd")
        c = cands.get((ad, sc))
        s = pack["scopes"].get(sc) or {}
        ok = (c and isinstance(amt, (int, float)) and amt > 0 and s.get("is_case_scope") and s.get("eligible")
              and c.get("ad_source") == "campaign" and (c.get("secondary") or {}).get("meets_limit") is True
              and (c.get("primary") or {}).get("status") == "confirmed")
        if not ok:
            notes.append(f"dropped {ad}/{sc}")
            continue
        lim = [left, amt]
        if c.get("cap_usd") is not None:
            lim.append(c["cap_usd"])
        if scope_left.get(sc) is not None:
            lim.append(scope_left[sc])
        new = round(min(lim), 2)
        if new <= 0:
            notes.append(f"dropped {ad}/{sc} (no room)")
            continue
        if new < amt - EPS:
            notes.append(f"clipped {ad}/{sc} {amt}->{new}")
        kept.append({**a, "allocation_usd": new})
        left -= new
        if scope_left.get(sc) is not None:
            scope_left[sc] -= new
    plan["allocations"] = kept
    known = pack["known_ids"]
    plan["evidence_refs"] = [r for r in plan.get("evidence_refs") or [] if r.get("source_id") in known]
    plan["comparisons"] = [c for c in plan.get("comparisons") or []
                           if c.get("status") != "analyzed" or c.get("comparison_id") in known]
    return plan, notes
