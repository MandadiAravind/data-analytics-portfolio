# Data Quality Rules

| Entity | Rule | Expected result |
|---|---|---|
| Patients | patient_id is present and unique | No blank or duplicate keys |
| Doctors | doctor_id is present and unique | No blank or duplicate keys |
| Appointments | appointment_id is present and unique | No blank or duplicate keys |
| Appointments | patient_id exists in patients | No orphan patient references |
| Appointments | doctor_id exists in doctors | No orphan doctor references |
| Appointments | status is Completed, Cancelled or No-show | No unexpected values |
| Admissions | admission_id is present and unique | No blank or duplicate keys |
| Admissions | patient_id exists in patients | No orphan patient references |
| Admissions | discharge date is on/after admission date | No negative date interval |
| Admissions | length_of_stay_days is positive | No zero/negative stays |
| Billing | bill_id is present and unique | No blank or duplicate keys |
| Billing | patient_id exists in patients | No orphan patient references |
| Billing | populated admission_id exists and belongs to same patient | No mismatched admission references |
| Billing | amount is non-negative | No negative amounts |

## Operational checks

- Compare source and target row counts per batch.
- Record pipeline run ID, source file, load timestamp, rows read and rows written.
- Quarantine or fail invalid rows rather than silently dropping them in production.
- Keep raw source files unchanged for traceability.
- Reconcile totals after transformations.
