# Healthcare Data Engineering Pipeline

> **Status: Project scaffold / in progress.** The repository currently contains the project plan, synthetic-data generator and starter Snowflake SQL. Azure resources, ADF pipelines, Snowflake execution and the Power BI report have not yet been created or tested.

## Project goal

Build an end-to-end data pipeline for a fictional healthcare provider. The pipeline will combine operational data from patients, doctors, appointments, admissions and billing into a Snowflake warehouse for operational reporting.

All records generated for this project are **synthetic**. Do not use real patient data, names, contact details, medical record numbers or other personal health information.

## Planned architecture

1. Python generates fictional CSV source files.
2. Azure Data Factory orchestrates ingestion.
3. Azure Data Lake Storage Gen2 stores the raw files.
4. Snowflake stores raw/staging data and transforms it into reporting tables.
5. Power BI connects to curated Snowflake tables for operational reporting.

## Planned datasets

| File | Grain | Example fields |
|---|---|---|
| patients.csv | One row per fictional patient | patient_id, age_band, city, registration_date |
| doctors.csv | One row per fictional doctor | doctor_id, department, specialty |
| appointments.csv | One row per appointment | appointment_id, patient_id, doctor_id, appointment_date, status |
| admissions.csv | One row per admission | admission_id, patient_id, department, admission_date, discharge_date |
| billing.csv | One row per bill | bill_id, patient_id, admission_id, bill_date, amount, payment_status |

The generator intentionally uses IDs and broad age bands rather than patient names or detailed clinical information.

## Repository structure

```text
Project-3-Healthcare-Data-Engineering/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── sample/
├── src/
│   └── generate_sample_data.py
├── snowflake/
│   ├── 01_database_and_schemas.sql
│   └── 02_transformations.sql
├── azure-data-factory/
│   └── implementation_guide.md
├── powerbi/
│   └── dashboard_plan.md
└── docs/
    └── data_dictionary.md
```

## Stage 1: Generate sample data

From the repository root:

```bash
cd Project-3-Healthcare-Data-Engineering
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python src/generate_sample_data.py
```

The script writes five CSV files into `data/sample/`. It uses only Python's standard library and creates reproducible fictional records using a fixed random seed.

## Stage 2: Azure setup (planned)

Create an Azure Data Lake Storage Gen2 account and containers/folders for raw source files. Create an Azure Data Factory instance and configure linked services for the storage account and Snowflake. Follow the checklist in [ADF implementation guide](azure-data-factory/implementation_guide.md).

**Cost note:** Azure and Snowflake usage may incur charges. Check current free-trial eligibility, pricing and budgets before creating resources. Stop or delete resources when not in use.

## Stage 3: Snowflake (starter SQL)

Run `snowflake/01_database_and_schemas.sql` in a Snowflake worksheet to create the project database and Bronze, Silver and Gold schemas. The SQL is a starting point and must be tested in your own Snowflake account.

After loading source files into Bronze tables, review and adapt `snowflake/02_transformations.sql`. It contains example deduplication and curated-table patterns; validate column types and results against the loaded data before using them.

## Stage 4: Power BI (planned)

See [Power BI dashboard plan](powerbi/dashboard_plan.md) for proposed report pages and KPIs. The dashboard is not included yet.

## Planned engineering features

- Multi-file ingestion with ADF
- Raw file retention in Azure Data Lake Storage
- Bronze / Silver / Gold data layers
- SQL-based cleansing and dimensional modelling
- Incremental ingestion using a reliable load timestamp or source watermark
- Pipeline run logging and failure handling
- Data-quality checks and reconciliation
- Power BI operational dashboard

## Validation checklist

- [ ] Run the Python generator and inspect all five CSV files.
- [ ] Validate row counts, uniqueness and foreign-key relationships.
- [ ] Create Azure storage and ADF resources with cost controls.
- [ ] Configure and test ADF linked services.
- [ ] Load sample CSVs into Snowflake Bronze tables.
- [ ] Run and validate Silver / Gold transformations.
- [ ] Implement and test incremental loading.
- [ ] Add failure logging and pipeline monitoring.
- [ ] Build and validate the Power BI report.
- [ ] Capture genuine screenshots and update this README with actual results.

## Responsible use

This is a fictional technical learning project, not a clinical system. It does not provide medical advice, patient-level predictions or real healthcare performance claims. Never upload real patient information to this public repository.

## Skills targeted

Python, SQL, Azure Data Factory, Azure Data Lake Storage Gen2, Snowflake, data modelling, data quality, orchestration and Power BI.
