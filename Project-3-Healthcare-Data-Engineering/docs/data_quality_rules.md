# Data Quality Rules — UCI Diabetes Dataset

These are proposed checks for the real UCI encounter dataset. Confirm the source schema and observed values before implementing them.

| Area | Proposed check |
|---|---|
| Encounter key | `encounter_id` should be present and unique per encounter |
| Patient key | `patient_nbr` should be present; repeated values are expected because one patient can have multiple encounters |
| Readmission outcome | `readmitted` should use the documented categories: `<30`, `>30`, `NO` |
| Hospital stay | `time_in_hospital` should be a positive whole number |
| Coded admission fields | Preserve source IDs and validate decoded values against `IDS_mapping.csv` |
| Missing values | Profile blank values and special markers such as `?`; do not replace them blindly |
| Duplicate records | Check duplicate encounter IDs and document the handling rule |
| Source reconciliation | Record raw and cleaned row counts and explain every excluded row |

## Important modelling note

An encounter is not the same as a unique patient. Keep encounter-level and patient-level counts separate. When joining or aggregating, check the intended grain to avoid multiplying rows.

## Operational checks

- Keep raw source files unchanged and outside Git.
- Record source file name, batch/run ID, load timestamp, rows read and rows written.
- Reconcile row counts between raw, cleaned and warehouse layers.
- Quarantine or report invalid records rather than silently dropping them.
- Do not describe the proposed checks as executed until test results are recorded.
