# Data Dictionary — UCI Diabetes 130-US Hospitals

**Source:** [UCI Diabetes 130-US Hospitals, 1999–2008](https://archive.ics.uci.edu/dataset/296/diabetes). The encounter CSV contains 101,766 rows. Confirm the downloaded file's exact header before building mappings.

One row represents a hospital encounter. A patient can have more than one encounter, so `patient_nbr` is not unique at encounter grain.

## Identifiers and demographics

| Column | Meaning |
|---|---|
| `encounter_id` | Unique identifier for a hospital encounter |
| `patient_nbr` | Identifier for a patient; can repeat across encounters |
| `race` | Recorded race category |
| `gender` | Recorded gender category |
| `age` | Age band, grouped into ten-year intervals |
| `weight` | Weight in pounds; substantial missingness is reported |

## Admission and stay

| Column | Meaning |
|---|---|
| `admission_type_id` | Coded type of admission; use IDS_mapping.csv to decode |
| `discharge_disposition_id` | Coded discharge destination/status; use IDS_mapping.csv to decode |
| `admission_source_id` | Coded source of admission; use IDS_mapping.csv to decode |
| `time_in_hospital` | Number of days in hospital |
| `payer_code` | Coded payer category |
| `medical_specialty` | Medical specialty of the admitting physician |

## Procedures and prior utilisation

| Column | Meaning |
|---|---|
| `num_lab_procedures` | Number of laboratory procedures |
| `num_procedures` | Number of non-laboratory procedures |
| `num_medications` | Number of medications |
| `number_outpatient` | Outpatient visits in the year before the encounter |
| `number_emergency` | Emergency visits in the year before the encounter |
| `number_inpatient` | Inpatient visits in the year before the encounter |
| `number_diagnoses` | Number of diagnoses recorded |

## Diagnosis and laboratory results

| Column | Meaning |
|---|---|
| `diag_1` | Primary diagnosis code |
| `diag_2` | Secondary diagnosis code |
| `diag_3` | Additional diagnosis code |
| `max_glu_serum` | Maximum glucose serum test result category |
| `A1Cresult` | HbA1c test result category |

## Medication columns

These columns record the medication status/change category represented in the source data. Preserve their original categories during initial ingestion.

`metformin`, `repaglinide`, `nateglinide`, `chlorpropamide`, `glimepiride`, `acetohexamide`, `glipizide`, `glyburide`, `tolbutamide`, `pioglitazone`, `rosiglitazone`, `acarbose`, `miglitol`, `troglitazone`, `tolazamide`, `examide`, `citoglipton`, `insulin`, `glyburide-metformin`, `glipizide-metformin`, `glimepiride-pioglitazone`, `metformin-rosiglitazone`, `metformin-pioglitazone`.

## Outcome and medication summary

| Column | Meaning |
|---|---|
| `change` | Whether diabetes medication was changed |
| `diabetesMed` | Whether any diabetes medication was prescribed |
| `readmitted` | Readmission outcome: `<30`, `>30` or `NO` |

## Missing values and coded lookups

The source uses `?` as a missing-value marker in some columns. Treat it as missing, not as a meaningful category or zero. The `IDS_mapping.csv` file provides lookup information for admission type, discharge disposition and admission source. Inspect its structure before importing it as a relational lookup table.
