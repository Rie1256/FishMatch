# BACKEND
"""Fish preparation options and bulk (quantity-based) pricing. The server is the only place that decides the final price."""
import json
import math

PREP = {"whole": "Whole (As Caught)", "scaled": "Scaled & Gutted (Linis na)", "sliced": "Sliced"}
MAX_TIERS = 6


def clean_prep(v):
    """Seller's enabled preparation options -> JSON text. At least one is required."""
    if isinstance(v, str):
        v = [v]
    if v is None:
        v = ["whole"]
    if not isinstance(v, (list, tuple)):
        raise ValueError("Choose at least one fish preparation option.")
    out = [k for k in PREP if k in [str(x).strip().lower() for x in v]]  # keeps the fixed order, drops unknown values
    if not out:
        raise ValueError("Choose at least one fish preparation option.")
    return json.dumps(out)


def prep_list(raw):
    try:
        out = [k for k in json.loads(raw or "[]") if k in PREP]
    except ValueError:
        out = []
    return out or ["whole"]


def _num(x, label):
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise ValueError("%s must be a number." % label)
    if not math.isfinite(v) or v <= 0 or v > 10000000:
        raise ValueError("%s must be greater than 0." % label)
    return v


def clean_tiers(raw, price):
    """Bulk rules -> JSON text. Each rule: {min_kg, mode: 'per_kg'|'total', value}.
    per_kg: value = discounted price for every kg.  total: value = fixed total price for min_kg kg."""
    if raw in (None, ""):
        return "[]"
    if not isinstance(raw, list):
        raise ValueError("Bulk discounts are not valid.")
    if len(raw) > MAX_TIERS:
        raise ValueError("You can add up to %d bulk discounts." % MAX_TIERS)
    out, seen = [], set()
    for t in raw:
        if not isinstance(t, dict):
            raise ValueError("Bulk discounts are not valid.")
        mode = str(t.get("mode") or "per_kg")
        if mode not in ("per_kg", "total"):
            raise ValueError("Bulk discount type must be per kg or fixed total.")
        min_kg = _num(t.get("min_kg"), "Bulk minimum kg")
        value = _num(t.get("value"), "Bulk price")
        if min_kg in seen:
            raise ValueError("Two bulk discounts have the same minimum kg (%g)." % min_kg)
        seen.add(min_kg)
        if mode == "per_kg" and value >= price:
            raise ValueError("A bulk price per kg must be lower than the regular price (%g)." % price)
        if mode == "total" and value >= min_kg * price:
            raise ValueError("A fixed bulk total for %g kg must be lower than the regular total (%g)." % (min_kg, round(min_kg * price, 2)))
        out.append({"min_kg": round(min_kg, 2), "mode": mode, "value": round(value, 2)})
    out.sort(key=lambda t: t["min_kg"])
    return json.dumps(out)


def tier_list(raw):
    try:
        return [t for t in json.loads(raw or "[]") if isinstance(t, dict)]
    except ValueError:
        return []


def quote(price, tiers, kg):
    """Price for `kg` kg. A tier applies from its minimum kg upward; the cheapest applicable tier wins.
    A fixed-total tier works out to total / min_kg per kg, applied to the whole order (so 7 kg at '420 for 5 kg' = 7 x 84)."""
    regular = round(kg * price, 2)
    best, hit = regular, None
    for t in tiers:
        if kg + 1e-9 < t["min_kg"]:
            continue
        rate = t["value"] if t["mode"] == "per_kg" else t["value"] / t["min_kg"]
        total = round(kg * rate, 2)
        if t["mode"] == "total" and abs(kg - t["min_kg"]) < 1e-9:
            total = round(t["value"], 2)
        if total < best:
            best, hit = total, t
    return {"regular_total": regular, "total": best, "discount": round(regular - best, 2),
            "per_kg": round(best / kg, 2) if kg else price, "tier": hit}
