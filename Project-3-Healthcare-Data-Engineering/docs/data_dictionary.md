# Data Dictionary

All values are generated locally and are fictional. Dates are randomly distributed across 2025. IDs are generated keys, not real-world identifiers.

| File | Column | Description |
|---|---|---|
| patients.csv | patient_id | Synthetic patient key |
| patients.csv | age_band | Broad age group |
| patients.csv | city | Fictional record's city category |
| patients.csv | registration_date | Registration date |
| doctors.csv | doctor_id | Synthetic doctor key |
| doctors.csv | department | Assigned department |
| doctors.csv | specialty | Department-related specialty label |
| appointments.csv | appointment_id | Synthetic appointment key |
| appointments.csv | patient_id | Reference to patients |
| appointments.csv | doctor_id | Reference to doctors |
| appointments.csv | appointment_date | Appointment date |
| appointments.csv | department | Doctor's department at generation time |
| appointments.csv | status | Completed, Cancelled or No-show |
| admissions.csv | admission_id | Synthetic admission key |
| admissions.csv | patient_id | Reference to patients |
| admissions.csv | department | Admitting department |
| admissions.csv | admission_date | Admission date |
| admissions.csv | discharge_date | Discharge date |
| admissions.csv | length_of_stay_days | Synthetic stay length in days |
| billing.csv | bill_id | Synthetic bill key |
| billing.csv | patient_id | Reference to patients |
| billing.csv | admission_id | Optional reference to an admission |
| billing.csv | bill_date | Bill date |
| billing.csv | amount | Synthetic numeric billing amount; no currency is assigned |
| billing.csv | payment_status | Paid, Pending or Partially Paid |
