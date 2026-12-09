# Healthcare Readmission Data Engineering Pipeline

> **Project status:** Project files now target the real UCI Diabetes 130-US Hospitals dataset. Local execution, Snowflake loading, Azure deployment and Power BI validation have not yet been completed. This is a learning project, not a deployed production pipeline.

## 1. Business problem

Explore historical hospital readmission patterns for encounters involving patients diagnosed with diabetes. The outcome field `readmitted` contains `<30`, `>30`, or `NO`.

This is descriptive analytics and data-engineering practice, not a clinical decision tool.

## 2. Dataset and attribution

**Source:** [UCI Machine Learning Repository — Diabetes 130-US Hospitals for Years 1999–2008](https://archive.ics.uci.edu/dataset/296/diabetes)

- 101,766 encounter records from 130 US hospitals and integrated delivery networks.
- 47 features plus encounter and patient identifiers and a readmission target.
- Source files: `diabetic_data.csv` and `IDS_mapping.csv`.
- License: Creative Commons Attribution 4.0 International (CC BY 4.0).

**Citation:** Clore, J., Cios, K., DeShazo, J., & Strack, B. (2014). *Diabetes 130-US Hospitals for Years 1999–2008*. UCI Machine Learning Repository. https://doi.org/10.24432/C5230J.

The source includes demographic and clinical attributes. Keep row-level files private; do not attempt re-identification or make individual medical decisions.

## 3. Architecture

```text
UCI source ZIP
  -> Raw CSV files committed in this repository
  -> Python + pandas (profile, clean, validate)
  -> ADLS Gen2 (raw landing)
  -> Azure Data Factory (copy/orchestration)
  -> Snowflake BRONZE (source records)
  -> Snowflake SILVER (typed and deduplicated encounters)
  -> Snowflake GOLD (readmission summaries)
  -> Power BI (readmission dashboard)
```

The UCI source is a static historical extract. Start with a full load. The optional MERGE script simulates an incremental batch; it is not a live UCI feed.

## 4. Project structure

```text
Project-3-Healthcare-Data-Engineering/
├── README.md
├── requirements.txt
├── .gitignore
├── data/raw/                  # Original UCI CSV files included in GitHub
├── data/processed/            # Cleaned output; Git-ignored
├── src/
│   ├── profile_data.py
│   ├── prepare_data.py
│   ├── validate_data.py
│   └── generate_sample_data.py  # Retired legacy stub
├── tests/test_data_quality.py
├── snowflake/
│   ├── 01_database_and_schemas.sql
│   ├── 02_transformations.sql
│   ├── 03_incremental_merge_pattern.sql
│   └── 04_load_data.sql
├── azure-data-factory/
├── powerbi/
└── docs/
```

## 5. Download the data

Follow [docs/real_dataset_setup.md](docs/real_dataset_setup.md).

1. The original `diabetic_data.csv` and `IDS_mapping.csv` files are already included in `data/raw/`.
2. Download them directly from this repository if needed; the official UCI ZIP is also linked in `data/raw/README.md` only if you want the source archive.
3. Do not commit locally generated processed outputs.
4. Install dependencies: `python -m pip install -r requirements.txt`.

## 6. Run the local Python workflow

Run these commands from the Project 3 folder:

```bash
python src/profile_data.py
python src/prepare_data.py
python src/validate_data.py
python -m unittest discover -s tests -v
```

- `profile_data.py` shows the shape, columns, sample rows, missing markers and readmission categories.
- `prepare_data.py` treats `?` as missing, removes duplicate encounter IDs, converts selected count/day columns to numeric and writes `data/processed/encounters_clean.csv`.
- `validate_data.py` checks encounter IDs, patient identifiers, readmission categories and hospital-stay values.
- Unit tests use a small in-memory example and do not need the full source file.

The cleaning process preserves repeated `patient_nbr` values because one patient can have multiple encounters. IDs remain text.

## 7. Snowflake

Run the SQL files in this order after reviewing the actual CSV headers:

1. `01_database_and_schemas.sql` — creates BRONZE, SILVER and GOLD schemas and the raw table.
2. `04_load_data.sql` — loads the 50 source fields from the staged `diabetic_data.csv`.
3. `02_transformations.sql` — creates the cleaned Silver encounter table and Gold readmission views.
4. `03_incremental_merge_pattern.sql` — optional simulated second-batch MERGE exercise.

`IDS_mapping.csv` has multiple lookup sections. Inspect it separately before designing a lookup table; it is not loaded by the encounter COPY command.

These SQL scripts are starter implementations and have not yet been executed in a Snowflake account. Reconcile source and target counts before using the views.

## 8. Azure Data Factory

Follow [the implementation guide](azure-data-factory/implementation_guide.md) and [pipeline design](azure-data-factory/pipeline_design.md). The planned pipeline copies the original encounter file from ADLS Gen2 into Snowflake Bronze. Use secure authentication and never commit credentials.

## 9. Power BI

Follow [the dashboard plan](powerbi/dashboard_plan.md) and [DAX measures](powerbi/measures.dax). The proposed report covers encounter totals, unique patients, readmission categories, length of stay, age bands and medical specialty. A PBIX file is not included yet.

## 10. Data quality and responsible use

See [data dictionary](docs/data_dictionary.md) and [quality rules](docs/data_quality_rules.md).

- One row represents an encounter, not necessarily a unique person.
- `patient_nbr` may repeat; use distinct count for unique patients.
- Treat `?` as missing, not zero.
- Check encounter-key uniqueness and valid readmission categories.
- Preserve the original raw extract and reconcile row counts.
- Describe results as historical associations, not causal or clinical conclusions.

## 11. Completion checklist

- [x] Project design and documentation switched to the UCI dataset.
- [x] Python profiling, cleaning and validation starter scripts added.
- [x] Unit tests updated for UCI encounter-cleaning rules.
- [x] Snowflake schema, load, transformation and simulated MERGE SQL updated.
- [x] ADF guides and Power BI dashboard plan updated.
- [x] Add the original UCI source CSV files to the GitHub repository.
- [ ] Run profiling, cleaning and unit tests; record actual output.
- [ ] Validate Snowflake SQL and reconcile loaded rows.
- [ ] Build and test the ADF pipeline.
- [ ] Build and validate the Power BI report.
- [ ] Add genuine screenshots and execution evidence.

**Status honesty:** checked items mean files have been added to GitHub. They do not mean the scripts, SQL, cloud pipeline or dashboard have been executed successfully.
