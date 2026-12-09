# Healthcare Readmission Data Engineering Pipeline

> **Project status:** The repository structure and starter implementation have been switched to the real UCI Diabetes 130-US Hospitals dataset. Local execution, Azure deployment, Snowflake loading and Power BI validation have not yet been completed. This is a learning project, not a deployed production pipeline.

## 1. Business problem

Explore historical hospital readmission patterns for encounters involving patients diagnosed with diabetes. The main outcome field is `readmitted`: `<30`, `>30`, or `NO`.

This is descriptive analytics and data-engineering practice, not a clinical decision tool. The records are historical and must not be used to make medical decisions.

## 2. Dataset and attribution

**Source:** [UCI Machine Learning Repository — Diabetes 130-US Hospitals for Years 1999–2008](https://archive.ics.uci.edu/dataset/296/diabetes)

- 101,766 encounter records from 130 US hospitals and integrated delivery networks.
- UCI lists 47 features; the CSV also includes encounter and patient identifiers and the readmission target.
- Includes admission information, length of stay, diagnoses, procedures, medications and prior visit counts.
- Source files: `diabetic_data.csv` and `IDS_mapping.csv`.
- License: Creative Commons Attribution 4.0 International (CC BY 4.0).

**Citation:** Clore, J., Cios, K., DeShazo, J., & Strack, B. (2014). *Diabetes 130-US Hospitals for Years 1999–2008*. UCI Machine Learning Repository. https://doi.org/10.24432/C5230J.

The data includes demographic attributes such as age, gender and race. Do not publish raw encounter-level files in this repository, attempt re-identification, or use these records for decisions about individuals.

## 3. Target architecture

```text
UCI source ZIP
     |
     v
Local raw CSV files (data/raw; excluded from Git)
     |
     v
Python + pandas (profile, clean and validate)
     |
     v
Azure Data Lake Storage Gen2 (raw landing zone)
     |
     v
Azure Data Factory (copy and orchestration)
     |
     v
Snowflake BRONZE (source encounter records)
     |
     v
Snowflake SILVER (typed and deduplicated encounters)
     |
     v
Snowflake GOLD (readmission reporting views)
     |
     v
Power BI (readmission and hospital stay dashboard)
```

The UCI source is a static historical extract. The first pipeline run should be a full load. The optional MERGE SQL is a technical learning example, not evidence that UCI publishes ongoing updates.

## 4. Repository structure

```text
Project-3-Healthcare-Data-Engineering/
├── README.md
├── requirements.txt
├── .gitignore
├── data/raw/                 # Downloaded source files; excluded from Git
├── data/processed/           # Locally generated cleaned CSV; excluded from Git
├── src/
│   ├── profile_data.py
│   ├── prepare_data.py
│   ├── generate_sample_data.py  # Retired legacy stub
│   └── validate_data.py        # Retired legacy stub
├── tests/test_data_quality.py
├── snowflake/
├── azure-data-factory/
├── powerbi/
└── docs/
```

The old synthetic-data generator and validator are now retired stubs that explain the replacement workflow. Do not use them to generate project data.

## 5. Download the data

Follow [docs/real_dataset_setup.md](docs/real_dataset_setup.md).

1. Download the official UCI ZIP.
2. Extract `diabetic_data.csv` and `IDS_mapping.csv` into `data/raw/`.
3. Keep raw files local; Git ignores `data/raw/`.
4. Install dependencies: `python -m pip install -r requirements.txt`.

## 6. Run the local Python workflow

Run these commands from the Project 3 folder:

```bash
python src/profile_data.py
python src/prepare_data.py
python -m unittest discover -s tests -v
```

- `profile_data.py` displays row/column counts, a preview, missing-value markers and readmission categories.
- `prepare_data.py` replaces the source marker `?` with missing values, removes duplicate encounter IDs, converts selected count/day columns to numeric, and writes `data/processed/encounters_clean.csv`.\n- `validate_data.py` checks encounter IDs, patient identifiers, readmission categories and hospital-stay values.
- The unit tests use a small in-memory example and do not require uploading real records.

The preparation script preserves repeated `patient_nbr` values because one patient can have multiple encounters. It keeps identifiers as text and does not silently treat `?` as zero.

## 7. Snowflake

The `snowflake/` folder contains a BRONZE schema (`01_database_and_schemas.sql`), raw CSV load command (`04_load_data.sql`), SILVER cleaning query and GOLD readmission views (`02_transformations.sql`), plus an optional simulated MERGE example (`03_incremental_merge_pattern.sql`). Review column mappings against the downloaded CSV header before loading. The mapping file `IDS_mapping.csv` must be inspected separately; do not assume its sectioned layout is a simple flat CSV.

Execute SQL only in your own Snowflake account after confirming the table and file-format mappings. Reconcile source and target row counts. The scripts have not yet been run against a Snowflake account.

## 8. Azure Data Factory

Follow:
- [ADF implementation guide](azure-data-factory/implementation_guide.md)
- [Pipeline design](azure-data-factory/pipeline_design.md)

The planned pipeline copies the original encounter CSV from ADLS Gen2 to Snowflake Bronze and records run counts. The UCI source is static; start with a one-time full load. Store credentials securely and never commit them.

## 9. Power BI

Follow:
- [Dashboard plan](powerbi/dashboard_plan.md)
- [DAX measures](powerbi/measures.dax)

The proposed report includes encounter totals, distinct patient counts, readmission categories, average length of stay and age-band comparisons. A PBIX file is not included yet.

## 10. Data quality and responsible use

See [data dictionary](docs/data_dictionary.md) and [quality rules](docs/data_quality_rules.md).

- One row represents an encounter, not necessarily a unique person.
- `patient_nbr` may repeat; use distinct count for unique patients.
- Treat `?` as a missing-value marker, not a valid category.
- Validate encounter key uniqueness and readmission categories.
- Keep the raw extract unchanged and reconcile row counts after cleaning.
- Describe results as historical associations, not causal or clinical conclusions.

## 11. Completion checklist

- [x] Switched project design and documentation to the real UCI dataset.
- [x] Added local profiling and cleaning starter scripts.
- [x] Replaced the old synthetic tests with UCI cleaning-rule unit tests.
- [x] Reworked Snowflake SQL, ADF guides, and Power BI plan for encounter/readmission data.\n- [x] Added an explicit Snowflake COPY INTO script for the 50 source encounter fields.
- [ ] Download and inspect the original UCI files locally.
- [ ] Run profiling, cleaning and unit tests; record actual output.
- [ ] Validate Snowflake SQL and reconcile loaded rows.
- [ ] Build and test the ADF pipeline.
- [ ] Build and validate the Power BI report.
- [ ] Add genuine screenshots and execution evidence.

**Status honesty:** checked items mean the files/documentation have been added to GitHub. They do not mean the scripts, SQL, cloud pipeline or dashboard have been executed successfully.
