# Data preparation, model and reporting methodology

## Original engineering workflow

The source implementation used manual operational-system extracts, SQL Server BULK INSERT for repeatable loading, SQL views for consolidation, reference joins and cleaning, and a Power BI Import model. The original preparation covered up to 8 million rows across 2025 and 2026. These are the author's production-workflow details; the original records and connection settings are excluded from this repository.

The public model instead loads independently generated synthetic data embedded in Power Query M. It does not execute the illustrative SQL script during refresh. The public example is smaller and makes no claim to reproduce production refresh performance.

## Data classification and grain

| Entity | Grain and provenance |
| --- | --- |
| Transaction activity (`SAHAFA`) | One synthetic invoice/publication line; 2025 and 2026 through 3 October 2026 |
| Prior-year summary (`CA_2025`) | Synthetic 2025 month/category/origin revenue derived from the generated transactions |
| Revenue budget (`BUDGET_2026`) | Generated monthly category/origin target |
| Modern Trade prior year and budget | Generated month/retail-chain summaries and targets |
| Customer lookup | Fictional customer accounts and retail-chain membership |
| Publication lookup | Retained publication names and original publisher artwork URLs; categories and origins are displayed in English |
| Agency lookup | Retained agency and region labels; transaction allocations are generated |

Dates, invoice identifiers, customer identities, quantities, selling prices, discounts and financial values are generated independently. The generator never reads operational financial records. Keeping a publication or city name does not imply that its displayed performance reflects a real business result.

## Model

The model contains a transaction fact, calendar, publication and agency dimensions, budgets and prior-year summaries. It retains the source report's physical bindings, including several many-to-many comparison relationships and explicit `TREATAS` scope mapping in the budget measures. Hidden automatic date tables support existing date hierarchies. These choices preserve the analytical interactions; the model should be reviewed against new business requirements before production reuse.

French physical table, column and measure identifiers remain where needed for bindings. Visible report content and demonstration category/customer values use English. Unused source linguistic metadata, live SQL connections and local caches are excluded.

## Metric definitions

| Metric | Definition |
| --- | --- |
| Revenue 2026 | Sum of net transaction revenue with year = 2026 |
| Comparable 2025 revenue | Prior-year transaction revenue through the same month and day as the current cutoff |
| Units sold | Copies supplied less unsold copies |
| Copies supplied | Gross circulation quantity before unsold returns |
| Unsold rate | Unsold copies divided by copies supplied |
| Customers served | Distinct customers with positive sales in the current scope |
| Budget to date | Full monthly budgets through the latest reporting month; no daily prorata |
| Gap | Actual minus comparison value |
| Gap % | Gap divided by the comparison value; blank/zero handling follows the measure |
| Contribution | Entity value divided by the applicable selection total |

Amounts use MAD. M means millions and k means thousands; unit counts and percentages are labeled separately. October is partial in the default scenario. A last-month percentage decrease can therefore reflect an incomplete reporting month.

## Reproduction and validation

The generator uses Python's standard library and default seed 20261206. It writes CSVs and matching embedded M payloads. Independent validation checks CSV hashes, decoded payloads, row counts, arithmetic consistency, reference keys and financial totals. The DAX smoke test compares the loaded native model with the independently aggregated demonstration totals.

Gallery screenshots and PDF pages show default views. The interactive model also supports filters, ranking and comparison switches. Static PDF output cannot reproduce those interactions.

## Limitations

The demo contains 46,152 transactions and is not an 8-million-row performance benchmark. It does not include production orchestration, refresh scheduling, row-level security or Power BI Service deployment. Retained publication and agency names are reference labels; no affiliation or endorsement is implied.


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


## Case-study evidence

[Business findings](analysis.md) · [Actual relationship diagram](data-model.md) · [Read-only analysis script](../scripts/analyze_portfolio.py) · [Recorded findings](../checks/portfolio-insights.json)
