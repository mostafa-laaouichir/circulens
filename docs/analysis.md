# Press Distribution Insights — evidence and proposed tests

[Executive summary](../README.md#executive-summary) · [Gallery](gallery.md) · [Technical methodology](methodology.md) · [Computed evidence](../checks/portfolio-insights.json)

All customer identities, transactions, quantities and financial results are **synthetic seed 20261206**. Publication and agency names are retained labels, not actual performance disclosures. The original SQL work covered up to 8 million rows; this public example contains **46,152 generated rows**.

## 1. Revenue grows on a comparable cutoff

Revenue through **3 October 2026** totals **MAD 10,043,489.11**, versus **MAD 9,455,387.53** through **3 October 2025**. The increase is **MAD 588,101.58**, or **6.2%**. Both windows start on 1 January.

**Decision:** use that like-for-like comparison as the starting point, then inspect publication, customer and agency contributions. The result does not isolate price, mix or volume effects and cannot establish a cause of growth.

![Revenue, circulation, comparable prior year and budget in the overview](overview.png)

## 2. Revenue growth and circulation efficiency are separate

Of **1,289,351 supplied copies**, **864,739 are sold** and **424,612 unsold**. Unsold copies represent **32.9% of supplied volume**. The arithmetic reconciles supplied minus unsold to sold.

**Decision:** screen publication/agency combinations for both high unsold rates and meaningful volume, then test smaller allocations while monitoring service levels. A high percentage on a very small base should not automatically lead the worklist.

No per-copy distribution cost, contribution margin or stockout-service measure is available. Consequently this is a test proposal, not a calculation of attainable cost savings or an automatic allocation rule.

![Publication sales and unsold-rate detail with retained publisher artwork](publications.png)

## 3. Do not mistake a partial month for a completed-month collapse

October contains only **3 days** and **MAD 113,941.12 revenue**, compared with **MAD 1,183,265.12 full-month budget**. The displayed gap is therefore **-90.4%** against a denominator covering the full month.

**Decision:** label the cutoff and use completed months, a same-day comparator or an agreed prorated target before judging October. This explains the comparison basis; it does not claim that a particular prorata rule is already implemented in the report.

## Data structure and initial checks

The main fact is an invoice/publication line. Calendar, publication and agency dimensions support analysis; separate monthly budgets and prior-year summaries provide comparison data. The retained comparison relationships include many-to-many and inactive links, documented explicitly in the [actual model diagram](data-model.md).

CSV/embedded-payload equality, source keys, circulation arithmetic and six native Power BI control totals were checked. [Project checks](../checks/project-validation.json) · [Native model reconciliation](../checks/native-model-validation.json).

## Assumptions and caveats

- The comparable revenue figure above comes from transaction-level 2025 data at the same day cutoff. Other monthly summary views can use full-month comparison tables; their basis is documented separately.
- Budget includes full months through October. The synthetic scenario is not a refresh-speed benchmark for the original 8-million-row implementation.
- Revenue is net sales value, not profit or cash collected. Unsold volume alone does not quantify financial loss.
- Publication artwork loads from original external URLs; logos and retained names imply no affiliation or endorsement.

## Reproduce the findings

```bash
python scripts/analyze_portfolio.py
```

Add `--write` to update the evidence JSON. The script reads the public CSVs, checks the circulation identity and records the exact cutoff and source hashes. It does not regenerate or change any facts.
