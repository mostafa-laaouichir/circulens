# Press Distribution Insights

**Are sales growing—and how efficiently are supplied copies being sold?**

A commercial and circulation case study for distribution managers. It connects net revenue, copies supplied, unsold returns, customers and agencies so growth can be assessed alongside allocation efficiency.

[Executive summary](#executive-summary) · [Recommendations](#recommendations) · [Dashboard PDF](docs/Press-Distribution-Insights-Dashboard.pdf) · [Technical methodology](docs/methodology.md)

## Project background

The original preparation consolidated **up to 8 million rows across 2025–2026** using SQL Server loading, cleaning and joins before a Power BI Import model. I built the reporting around publication, customer, agency and retail-chain questions.

The public scenario has **46,152 generated transaction rows**, 27 retained publication names, 24 agency labels and 240 fictional customers. **Customers, quantities, transactions and financial results are synthetic; publication and agency names do not represent real performance.**

## Executive summary

Through **3 October 2026**, the demo generates **MAD 10.04M revenue**, **6.2% above the same period in 2025**. However, **32.9% of supplied copies are unsold**. Revenue growth and circulation efficiency therefore need separate review.

| Finding | Why it matters |
| --- | --- |
| **MAD 588.1k more revenue** than 1 January–3 October 2025 | The comparison uses the same cutoff, making the growth statement interpretable. |
| **424,612 unsold copies out of 1,289,351 supplied** | A stronger revenue total does not establish that publication allocations are efficient. |
| **Only 3 October days are recorded**, versus a full-month budget | The apparent **90.4% monthly gap** is not a completed-month performance result. |

## Dashboard preview

![Welcome page: press distribution revenue, target context and circulation briefing](docs/landing.png)

[See the six dashboard views](docs/gallery.md) · [Read the evidence and analysis](docs/analysis.md)

## Recommendations

- **Distribution manager:** identify publication/agency combinations with high unsold rates and meaningful supplied volume; test smaller allocations and monitor service levels.
- **Commercial controller:** compare year-to-date revenue at the same cutoff, then use completed months to assess the pattern behind growth.
- **Reporting owner:** label partial-month results explicitly and use an agreed comparable or prorated target before judging October attainment.

These are hypotheses and proposed tests for synthetic data, not proven cost savings or recommendations about the named publishers.

## My contribution

- Consolidated and cleaned the original two-year extracts using SQL Server before loading Power BI in Import mode.
- Defined revenue, circulation, comparable-period and budget measures, keeping sold and supplied copies distinct.
- Built native and HTML reporting, generated an independent public dataset, and reconciled six native Power BI control totals to CSV calculations.

**Tools:** SQL Server, Power BI, Power Query, DAX, HTML/CSS/JavaScript, SVG and Python.

## Explore the evidence

- [Detailed findings, assumptions and proposed tests](docs/analysis.md)
- [Data model and relationship diagram](docs/data-model.md)
- [Preparation, comparison rules and setup](docs/methodology.md)
- [Illustrative SQL staging workflow](sql/demo_pipeline.sql)
- [Recompute the findings](scripts/analyze_portfolio.py) · [Recorded results](checks/portfolio-insights.json)

## Open the project

[Download the editable project](https://github.com/mostafa-laaouichir/press-distribution-insights/releases/latest), open `Press Distribution Insights.pbip`, and select **Home → Refresh**. Embedded Import data makes the public report independent of SQL Server. [Full setup instructions](docs/methodology.md#open-the-project).

Report and analysis by **[Mostafa Laaouichir](https://github.com/mostafa-laaouichir)**. [Artwork and component notices](THIRD_PARTY_NOTICES.txt).
