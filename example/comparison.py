"""Offline illustration of one pre-reviewed comparison group. All inputs are fictional."""
from dataclasses import dataclass
from statistics import median
from fractions import Fraction


@dataclass(frozen=True)
class Offer:
    owner: str  # stable ID shared by branches
    group: str  # market, service, package scope and any page band
    total_cents: int
    pricing: str = "fixed_once"
    filing: str = "extra"
    included_cents: int | None = None
    approved: bool = True
    promotion: bool = False


def compare(offers, group):
    """Leave all source rows intact. Return the cohort size even if the summary is held."""
    by_owner = {}
    for row in offers:
        if not row.approved or not row.owner.strip() or row.group != group:
            continue
        if row.pricing != "fixed_once" or row.promotion:
            continue
        fee = row.total_cents
        if row.filing == "included":
            if row.included_cents is None or row.included_cents < 0:
                continue
            fee -= row.included_cents
        elif row.filing not in ("extra", "not_applicable") or row.included_cents is not None:
            continue
        if fee <= 0:
            continue
        by_owner[row.owner] = min(fee, by_owner.get(row.owner, fee))
    values = sorted(by_owner.values())
    if len(values) < 5:
        return len(values), None
    # Fraction preserves half a cent when the middle pair sums to an odd number.
    return len(values), (values[0], median(map(Fraction, values)), values[-1])


def describe(result):
    firms, summary = result
    if summary is None:
        return f"{firms} firms, too few for a median"
    low, mid, high = (f"${float(v) / 100:,.2f}" for v in summary)
    return f"{firms} firms, low {low}, median {mid}, high {high}"


if __name__ == "__main__":
    key = "CA / LLC formation / standard"
    rows = [Offer("A", key, 50000), Offer("A", key, 60000),
            Offer("B", key, 70000), Offer("C", key, 80000), Offer("D", key, 90000)]
    print("Five offers from four firms:", describe(compare(rows, key)))
    rows.append(Offer("E", key, 65000, filing="included", included_cents=5000))
    print("Add a fifth firm whose $650 includes a $50 filing charge:", describe(compare(rows, key)))
