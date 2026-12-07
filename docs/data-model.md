# Data model and relationship diagram

[Executive summary](../README.md#executive-summary) · [Business findings](analysis.md) · [Technical methodology](methodology.md)

## Relationship diagram

This diagram is derived from the existing [TMDL relationship definitions](../Press%20Distribution%20Insights.SemanticModel/definition/relationships.tmdl). It documents the implementation rather than proposing a different schema. Physical identifiers are retained so a reviewer can trace a relationship back to the model.

```mermaid
erDiagram
    SAHAFA }o--o{ BUDGET_2026 : "ORIGINE"
    SAHAFA }o--|| CALENDRIER : "date_piece"
    BUDGET_2026 }o--|| CALENDRIER : "Date"
    BUDGET_MODERN_TRADE }o--|| CALENDRIER : "Date '''"
    SAHAFA }o--o{ BUDGET_MODERN_TRADE : "Modern_trade"
    SAHAFA }o--|| Agences : "agence"
    SAHAFA }o--o{ BUDGET_2026 : "type_produit (inactive)"
    SAHAFA }o--o{ CA_2025 : "ORIGINE"
    SAHAFA }o--o{ CA_2025 : "type_produit (inactive)"
    CA_MODERN_TRADE }o--|| CALENDRIER : "Date '''"
    CA_MODERN_TRADE }o--o{ SAHAFA : "MODERN_TRADE"
    SAHAFA }o--|| DIM_TITRES : "TITRE"
```

The diagram shows **12 business relationships**. **3 automatic date-support relationships** are omitted, as are disconnected measure/selector tables. Entity names are normalized for diagram syntax. Cardinality comes from the model metadata; the ERD does not imply that every business entity has many rows in the current demonstration snapshot.

## Relationship details

| From column | To column | Cardinality | Cross-filter setting | Active |
| --- | --- | --- | --- | --- |
| `SAHAFA[ORIGINE]` | `BUDGET_2026[ORIGINE]` | many → many | Both directions | Yes |
| `SAHAFA[date_piece]` | `CALENDRIER[Date]` | many → one | One direction | Yes |
| `BUDGET_2026[Date]` | `CALENDRIER[Date]` | many → one | One direction | Yes |
| `BUDGET_MODERN_TRADE[Date ''']` | `CALENDRIER[Date]` | many → one | One direction | Yes |
| `SAHAFA[Modern_trade]` | `BUDGET_MODERN_TRADE[MODERN_TRADE]` | many → many | Both directions | Yes |
| `SAHAFA[agence]` | `Agences[agence]` | many → one | One direction | Yes |
| `SAHAFA[type_produit]` | `BUDGET_2026[CATEGORIE]` | many → many | One direction | No |
| `SAHAFA[ORIGINE]` | `CA_2025[ORIGINE]` | many → many | Both directions | Yes |
| `SAHAFA[type_produit]` | `CA_2025[CATEGORIE]` | many → many | Both directions | No |
| `CA_MODERN_TRADE[Date ''']` | `CALENDRIER[Date]` | many → one | One direction | Yes |
| `CA_MODERN_TRADE[MODERN_TRADE]` | `SAHAFA[Modern_trade]` | many → many | Both directions | Yes |
| `SAHAFA[TITRE]` | `DIM_TITRES[TITRE]` | many → one | One direction | Yes |

The ERD describes cardinality, not filter direction or query-time DAX behavior. The table above exposes bidirectional and inactive relationships explicitly. [Table and measure definitions](../Press%20Distribution%20Insights.SemanticModel/definition/tables) provide the remaining implementation detail.

## Grain, measures and initial checks

The [analysis](analysis.md#data-structure-and-initial-checks) explains source grains and the checks used before interpreting the findings. The [methodology](methodology.md) defines the measures, units, period rules and preparation workflow. See the linked native DAX checks and recorded validations there for the existing model reconciliation.

The press model retains several many-to-many comparison relationships and inactive category links. Budget measures also use explicit DAX scope mapping. It should not be described as a simple star schema; source row counts alone cannot prove that comparison filters are correct.
