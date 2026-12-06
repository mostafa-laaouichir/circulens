# Press Distribution Insights

### Revenue, circulation and channel performance

A Power BI reporting experience connecting publication sales, copies supplied, unsold copies, customers, agencies and Modern Trade accounts. It combines an executive overview with detailed comparisons and interactive HTML/SVG analysis.

**SQL Server · Power BI · Power Query · DAX · HTML/CSS/JavaScript · SVG · Python**

[Download the project](https://github.com/mostafa-laaouichir/press-distribution-insights/releases/latest) · [Dashboard PDF](docs/Press-Distribution-Insights-Dashboard.pdf) · [Methodology](docs/methodology.md)

**Customers, financial values, transactions and circulation quantities are independently generated synthetic data. Publication and agency names are retained reference labels. No operational records, original customer identities, credentials or live database connection are included.**

![Welcome page: reporting context, revenue, customers and target attainment](docs/landing.png)

## Business context

A distributor needs to understand both commercial results and circulation efficiency. Revenue can rise while unsold copies accumulate; a network total can also hide differences between agencies, publications and retail channels.

This report connects those questions across six pages. The public demonstration contains **27 publications, 24 agencies and 240 fictional customers**, with current-year activity through **3 October 2026** and a 2025 comparison period. Amounts use **MAD**.

## Data preparation and modeling

The original implementation started with **manual extracts from the operational data system**. I used **SQL Server BULK INSERT** to automate loading extracted files, then built **SQL views** for consolidation, joins and data cleaning before loading the prepared data into Power BI in **Import mode**. The original data preparation covered **up to 8 million rows across 2025 and 2026**.

```mermaid
flowchart LR
  A[Manual operational-system extracts: 2025 and 2026] --> B[SQL Server BULK INSERT]
  B --> C[SQL views: consolidate, clean and join]
  C --> D[Power BI Import model]
  D --> E[DAX measures and interactive reporting]
```

The public edition uses **46,152 generated transaction rows**, rather than the original operational volume. Its embedded Import partitions make it refreshable without SQL Server. A seeded Python generator reproduces the facts, budgets and reference extracts. The [SQL example](sql/demo_pipeline.sql) illustrates the staging and cleaning pattern using the synthetic files; it is separate from the public report's refresh path.

## Business questions

| Question | Analysis |
| --- | --- |
| Are revenue and circulation on track? | Overview: revenue, units sold, copies supplied, customers, budget and mix |
| Which publications drive sales and unsold stock? | Publications: daily and cumulative performance, volume and period comparisons |
| Which customers and segments contribute to revenue? | Customers: portfolio mix, contribution and comparable-period trends |
| Which agencies meet their targets? | Agencies: revenue, budget gaps, volumes and trends |
| How are retail chains performing? | Modern Trade: chain/customer detail and actual, prior-year and budget comparisons |

## Dashboard gallery

### Overview

![Overview: revenue against budget, circulation KPIs, publication mix and leading agencies](docs/overview.png)

### Publications

![Publication performance with daily sales, cumulative volumes and period comparisons](docs/publications.png)

### Customers

![Customer contribution, segment mix and comparable-period analysis](docs/customers.png)

### Agencies

![Agency performance, target gaps and monthly trends](docs/agencies.png)

### Modern Trade

![Retail chain performance against prior year and budget](docs/modern-trade.png)

## Analytical approach

- **Commercial and circulation measures stay distinct.** Revenue is net sales value; units sold equal supplied copies less unsold copies. Unsold rate uses supplied copies as the denominator.
- **Explicit comparisons.** Current-year activity is partial through the reporting cutoff. Prior-year transaction measures use the comparable cutoff; budget measures include complete months through the reporting month.
- **Connected investigation.** Readers can move between publications, customers, agencies and retail chains, change ranking metrics and compare selected periods.
- **Consistent presentation.** Charcoal and rose retain the original report's visual language. Visible titles, questions, navigation and demonstration values are English; some physical model identifiers remain French to preserve bindings.

See [methodology](docs/methodology.md) for the source grains, calculations, filter behavior and limitations, and [validation checks](checks/) for reproducible totals.

## Open the project

1. Download and extract the project ZIP from [Releases](https://github.com/mostafa-laaouichir/press-distribution-insights/releases/latest), or clone the repository.
2. Keep `Press Distribution Insights.pbip` beside its `.Report` and `.SemanticModel` folders.
3. Open the PBIP in Power BI Desktop and select **Home > Refresh**.
4. In Desktop edit mode, use **Ctrl+click** on navigation buttons. The custom HTML visuals contain their own metric and comparison controls.

No original database, local extraction folder or credentials are required. The HTML Content visual and the original publication artwork URLs can require internet access in Power BI Desktop. The PDF and gallery are static snapshots of the demonstration.

## Repository structure

| Path | Contents |
| --- | --- |
| `Press Distribution Insights.pbip` | Power BI project entry point |
| `Press Distribution Insights.Report/` | Six report pages, navigation and packaged custom visual |
| `Press Distribution Insights.SemanticModel/` | TMDL model, embedded Import data and DAX |
| `data/` | Synthetic CSVs, schema and retained publication/agency reference labels |
| `scripts/generate_demo.py` | Reproducible synthetic data generator |
| `scripts/validate_project.py` | Independent data, model and publication checks |
| `sql/demo_pipeline.sql` | Illustrative BULK INSERT and SQL-cleaning workflow |
| `docs/` | Dashboard gallery, PDF and methodology |
| `checks/` | Recorded totals and model smoke test |

## Reproduce the demonstration

```bash
python scripts/generate_demo.py
python scripts/validate_project.py
```

Refresh Power BI after regenerating data. The default seed is **20261206**. A different seed changes the expected values. Local Power BI caches and ad hoc query workspaces are excluded from the publication package.

This is a portfolio demonstration. It does not claim measured business impact, a production deployment or benchmarked refresh times. The original scale and SQL workflow describe the source implementation; they are distinct from this portable demo.

Report and analysis by **Mostafa Laaouichir**.
