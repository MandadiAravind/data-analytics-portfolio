# Power BI Dashboard — Hospital Readmission Analysis

> Planned report only. A PBIX file has not been created or validated yet.

## Data source and model

For the first report, connect Power BI to the detailed `HEALTHCARE_READMISSION.SILVER.ENCOUNTERS` table (or locally import `data/processed/encounters_clean.csv`). Rename the imported table to `Encounters` so the starter DAX in `measures.dax` works. The DAX column names are written in the original CSV's lowercase style; if connecting to Snowflake's uppercase column names, rename those columns in Power Query or adjust the DAX references.

Use the Snowflake Gold views as reconciliation/summary sources:
- `GOLD.READMISSION_OVERVIEW`
- `GOLD.READMISSION_BY_AGE`
- `GOLD.READMISSION_BY_SPECIALTY`

Avoid joining the separate aggregate views to each other; use the Silver encounter table for shared slicers and detailed measures.

## Page 1 — Readmission overview
- KPI: total encounters
- KPI: distinct patients
- KPI: encounters readmitted within 30 days
- KPI: average length of stay
- Donut: readmission outcome (`NO`, `>30`, `<30`)
- Column chart: encounters by readmission outcome

## Page 2 — Encounter patterns
- Bar chart: readmission outcome by age band
- Bar chart: average hospital stay by readmission outcome
- Chart: prior inpatient visits by readmission outcome (descriptive association only)
- Slicers: age band, gender, race, admission type

## Page 3 — Hospital specialty
- Bar chart: encounter volume by medical specialty
- Stacked bar: readmission category by medical specialty
- Filter: specialty

## Modelling and interpretation notes
- One row represents an encounter, not a unique person.
- `patient_nbr` may repeat; use distinct count for unique patients.
- `readmitted = <30` means readmission within 30 days; it is not a causal risk estimate.
- Demographic and specialty comparisons are descriptive, not clinical recommendations.
- The data is historical (1999–2008), so it should not be presented as current hospital performance.

## Validation
Reconcile Power BI totals with Snowflake Gold view counts. Do not claim the dashboard is complete until the PBIX is built and checked.
