import csv

from inventory import scan


def score(criticality, exposure, years, weights=(40, 30, 30)):
    if not (
        1 <= criticality <= 5
        and 1 <= exposure <= 5
        and years >= 0
        and len(weights) == 3
        and min(weights) >= 0
        and sum(weights) == 100
    ):
        raise ValueError("Invalid risk inputs")
    return round(
        weights[0] * criticality / 5
        + weights[1] * exposure / 5
        + weights[2] * min(years / 15, 1),
        2,
    )


def prioritize(directory="samples", metadata="data/assets.csv", weights=(40, 30, 30)):
    with open(metadata, newline="") as f:
        context = {r["asset"]: r for r in csv.DictReader(f)}
    rows = scan(directory)
    for row in rows:
        m = context.get(row["asset"])
        value = None
        if m and row["status"] == "quantum-vulnerable":
            try:
                value = score(
                    int(m["criticality"]),
                    int(m["exposure"]),
                    int(m["retention_years"]),
                    weights,
                )
            except (ValueError, KeyError):
                pass
        row.update(
            score=value,
            priority="REVIEW"
            if value is None
            else "HIGH"
            if value >= 75
            else "MEDIUM"
            if value >= 40
            else "LOW",
        )
    return sorted(
        rows, key=lambda r: -1 if r["score"] is None else r["score"], reverse=True
    )
