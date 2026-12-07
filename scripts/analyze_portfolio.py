"""Recompute the published press-distribution findings from synthetic CSVs.
Run: python scripts/analyze_portfolio.py [--write]
Prior-year revenue uses the same month/day cutoff; budgets use full months.
"""

from pathlib import Path
from decimal import Decimal
from collections import defaultdict
import argparse, csv, hashlib, json

ROOT = Path(__file__).resolve().parents[1]
D = Decimal

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def total(rows, field):
    return sum((D(str(r[field])) for r in rows), D(0))

def number(value, digits=6):
    return float(round(value, digits))

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""): h.update(block)
    return h.hexdigest()

def emit(result, write):
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if write:
        (ROOT / "checks/portfolio-insights.json").write_text(text, encoding="utf-8", newline="\n")
    print(text, end="")

def analyze():
    path = ROOT / "data/SAHAFA.csv"
    rows = read_csv(path)
    current = [r for r in rows if r["date_piece"].startswith("2026")]
    cutoff = max(r["date_piece"] for r in current)
    prior_cutoff = "2025" + cutoff[4:]
    prior = [r for r in rows if "2025-01-01" <= r["date_piece"] <= prior_cutoff]
    revenue = total(current, "montant_net")
    old = total(prior, "montant_net")
    supplied = total(current, "fourni")
    sold = total(current, "VENTES")
    unsold = total(current, "invendu")
    assert supplied - unsold == sold
    origins = defaultdict(lambda:D(0))
    for r in current: origins[r["ORIGINE"]] += D(r["montant_net"])
    october = [r for r in current if r["date_piece"][:7] == cutoff[:7]]
    budget_path = ROOT / "data/BUDGET_2026.csv"
    budgets = read_csv(budget_path)
    month = int(cutoff[5:7])
    monthly_budget = total([r for r in budgets if int(r["NUMERO_DU_MOIS"]) == month], "BUDGET")
    return {
        "classification": "synthetic customer identities, transactions, amounts and quantities; reference publication and agency labels retained",
        "cutoff": cutoff,
        "priorYearCutoff": prior_cutoff,
        "metrics": {
            "revenueMad": number(revenue, 2),
            "comparablePriorRevenueMad": number(old, 2),
            "revenueGrowthPct": number((revenue / old - 1) * 100),
            "revenueIncreaseMad": number(revenue - old, 2),
            "copiesSupplied": int(supplied),
            "copiesSold": int(sold),
            "copiesUnsold": int(unsold),
            "unsoldRatePct": number(unsold / supplied * 100),
            "currentMonthDaysCovered": int(cutoff[-2:]),
            "currentMonthRevenueMad": number(total(october, "montant_net"), 2),
            "currentMonthFullBudgetMad": number(monthly_budget, 2),
            "currentMonthGapPct": number((total(october, "montant_net") / monthly_budget - 1) * 100),
        },
        "originRevenueMad": {k:number(v, 2) for k,v in sorted(origins.items())},
        "sourcesSha256": {p.name:digest(p) for p in [path, budget_path]},
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    emit(analyze(), parser.parse_args().write)
