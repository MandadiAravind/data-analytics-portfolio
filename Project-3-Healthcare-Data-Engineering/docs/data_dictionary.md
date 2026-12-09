# Data Dictionary — UCI Diabetes 130-US Hospitals

**Source:** [UCI dataset 296](https://archive.ics.uci.edu/dataset/296/diabetes).

The source dataset contains 101,766 encounter records. We will complete this dictionary after downloading and inspecting the official CSV headers and mapping file. Do not use the old synthetic-patient dictionary below as a description of the UCI source.

Key fields to investigate first:

| Field | Meaning |
|---|---|
| `encounter_id` | Unique hospital encounter identifier |
| `patient_nbr` | Patient identifier; a patient may have multiple encounters |
| `admission_type_id` | Coded admission type; decode with `IDS_mapping.csv` |
| `discharge_disposition_id` | Coded discharge disposition; decode with `IDS_mapping.csv` |
| `admission_source_id` | Coded admission source; decode with `IDS_mapping.csv` |
| `time_in_hospital` | Number of days in hospital |
| `readmitted` | Readmission outcome: `<30`, `>30` or `NO` |

The CSV also contains demographic, diagnosis, procedure, medication and prior-utilisation fields. Verify exact column names and values from the downloaded source before defining transformations.
