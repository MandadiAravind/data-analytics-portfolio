# Power BI Dashboard — Hospital Readmission Analysis

## Data source
Use the Snowflake Gold views after they have been created and reconciled:
- `HEALTHCARE_READMISSION.GOLD.READMISSION_OVERVIEW`
- `HEALTHCARE_READMISSION.GOLD.READMISSION_BY_AGE`

For initial local practice, use `data/processed/encounters_clean.csv` after running the Python preparation script.

## Page 1 — Readmission overview
- KPI: total encounters
- KPI: unique patients
- KPI: encounters readmitted within 30 days
- KPI: average length of stay
- Donut: readmission outcome (`NO`, `>30`, `<30`)
- Column chart: encounters by readmission outcome

## Page 2 — Encounter patterns
- Bar chart: readmission outcome by age band
- Bar chart: average hospital stay by readmission outcome
- Scatter or column chart: prior inpatient visits vs readmission category (interpret as association only)
- Slicers: age band, gender, race, admission type

## Modelling notes
- One row represents an encounter, not a unique person.
- `patient_nbr` may repeat across encounters; use distinct count for unique patients.
- Treat `readmitted = <30` as the under-30-day category. Do not call it a causal risk estimate.
- Demographic comparisons are descriptive and must not be used for individual decisions.

No PBIX file is included. Build and validate the report before adding screenshots or claiming it is complete.
