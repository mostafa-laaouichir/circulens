# CircuLens — data package

CSV extracts and reference lookups used by the downloadable Power BI model. The matching Power Query payloads are embedded in the semantic model so refresh does not require an operational SQL connection.

[Source scope and provenance](../docs/data-provenance.md) · [Table grain and metric definitions](../docs/methodology.md) · [Relationship diagram](../docs/data-model.md)

Use `scripts/validate_project.py` to check file hashes, embedded records and independent totals. Editing a CSV alone does not update the embedded model.
