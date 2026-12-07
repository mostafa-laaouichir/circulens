# CircuLens — reproduction and validation

From the repository root:

```bash
python scripts/validate_project.py
python scripts/analyze_portfolio.py
```

The validator reconciles the CSV package to the embedded Power Query records. The analysis script recomputes the findings without changing the Power BI model.

For data generation and refresh instructions, see the [technical methodology](../docs/methodology.md) and [data provenance](../docs/data-provenance.md). Running the generator rewrites the data package and embedded payloads; it is separate from the original SQL ingestion workflow.
