# Healthcare Readmission Data Engineering Pipeline

> **Project direction updated:** This project now uses the real, publicly available UCI Diabetes 130-US Hospitals dataset. The dataset is historical (1999–2008), contains 101,766 hospital encounter records and is licensed under CC BY 4.0. This repository documents a learning project; Azure and Snowflake deployment, pipeline execution and dashboard validation are not yet complete.

## 1. Business problem

Explore hospital readmission patterns for encounters involving patients diagnosed with diabetes. The main outcome field is `readmitted`, with values representing readmission within 30 days, after 30 days, or no recorded readmission.

This is an analytics and data-engineering exercise, not a clinical decision tool. The data is historical and must not be used to make medical decisions.

## 2. Real dataset

**Source:** [UCI Machine Learning Repository — Diabetes 130-US Hospitals for Years 1999–2008](https://archive.ics.uci.edu/dataset/296/diabetes)

- 101,766 encounter records from 130 US hospitals and integrated delivery networks.
- 47 listed features, with encounter and patient identifiers and a readmission outcome.
- Includes admission information, length of stay, diagnoses, procedures, medications and prior visit counts.
- The source files are `diabetic_data.csv` and `IDS_mapping.csv`.
- UCI lists the dataset under the Creative Commons Attribution 4.0 (CC BY 4.0) license.

**Required attribution:** Clore, J., Cios, K., DeShazo, J., & Strack, B. (2014). *Diabetes 130-US Hospitals for Years 1999–2008*. UCI Machine Learning Repository. https://doi.org/10.24432/C5230J.

The dataset contains demographic attributes such as age, gender and race. Although it is a public research dataset, treat row-level records carefully. Do not publish raw data copies or use it to identify or make decisions about individuals.

## 3. Target architecture

```text
UCI source ZIP
     |
     v
Local raw CSV files (data/raw; not committed to Git)
     |
     v
Python + pandas (profiling, cleaning and validation)
     |
     v
Azure Data Lake Storage Gen2 (raw/landing zone)
     |
     v
Azure Data Factory (copy and orchestration)
     |
     v
Snowflake BRONZE (raw encounter + ID mapping data)
     |
     v
Snowflake SILVER (typed, cleaned and documented data)
     |
     v
Snowflake GOLD (readmission and hospital operations marts)
     |
     v
Power BI (readmission and hospital stay dashboard)
```

The exact table design and pipeline mappings will be finalised after inspecting the source CSVs. Do not assume the previous synthetic five-table schema applies to this dataset.

## 4. Repository layout

```text
Project-3-Healthcare-Data-Engineering/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── raw/                 # Downloaded UCI files; excluded from Git
├── src/                     # Python profiling, cleaning and validation
├── tests/                   # Data-quality tests
├── snowflake/               # To be aligned to the UCI encounter dataset
├── azure-data-factory/      # Pipeline design and implementation notes
├── powerbi/                 # Dashboard plan and measures
└── docs/
    ├── real_dataset_setup.md
    ├── data_dictionary.md
    └── data_quality_rules.md
```

Some existing files were created for the earlier synthetic-data version. They are retained for reference but are **not the active implementation** until reviewed and rewritten for the UCI columns. In particular, do not run the old synthetic generator, validator, tests or SQL as if they apply to the UCI dataset.

## 5. Get the data

Follow [docs/real_dataset_setup.md](docs/real_dataset_setup.md).

1. Download the ZIP from the official UCI page.
2. Extract `diabetic_data.csv` and `IDS_mapping.csv` into `data/raw/`.
3. Keep the raw files local; Git ignores this folder.
4. We will inspect the real columns and data types before writing cleaning code.

## 6. Planned project stages

1. **Source inspection:** understand rows, columns, data types, missing-value markers and key fields.
2. **Python profiling and cleaning:** use pandas to profile nulls, duplicates, categories and invalid values; preserve a reproducible raw-to-clean process.
3. **Data quality:** define and test rules for encounter IDs, patient IDs, allowed readmission values and source-to-clean row reconciliation.
4. **Azure Data Factory:** create a pipeline to copy the source files into ADLS Gen2 and orchestrate loading. Configure secure connections; never commit credentials.
5. **Snowflake:** create BRONZE, SILVER and GOLD layers based on the actual dataset; validate counts and transformation results.
6. **Power BI:** build a dashboard for encounter volume, readmission categories, length of stay and selected operational breakdowns.
7. **Evidence:** capture genuine run results and screenshots only after completing each stage.

## 7. Learning approach

We will work from the downloaded data, one small step at a time. First we will open the CSV and understand what one row represents. Code will be introduced only when it solves a clear task, with each line explained in simple language.

## 8. Security, privacy and cost

- Do not upload raw encounter-level files to this public GitHub repository.
- Do not commit passwords, access keys, tokens, connection strings or personal account details.
- Use least-privilege access in Azure and Snowflake.
- Cloud resources may incur charges. Check pricing, configure budgets and stop compute resources when not in use.
- Do not present exploratory patterns as clinical conclusions or causal findings.

## 9. Skills targeted

Python, pandas, SQL, Azure Data Lake Storage Gen2, Azure Data Factory, Snowflake, data modelling, data quality, ETL/ELT, orchestration, Power BI, Git and GitHub.

## 10. Completion checklist

- [x] Switched project definition to the UCI real-world dataset.
- [x] Documented the official source, dataset scope, license and attribution.
- [x] Documented the target architecture and safe data-handling approach.
- [ ] Download and inspect the UCI source files locally.
- [ ] Build and run Python profiling and cleaning steps.
- [ ] Add and run data-quality tests against the real source.
- [ ] Design and execute Snowflake BRONZE, SILVER and GOLD transformations.
- [ ] Build and validate the Azure Data Factory pipeline.
- [ ] Build and validate the Power BI dashboard.
- [ ] Add genuine execution evidence and update this checklist.

**Status honesty:** only checked items above are complete. Do not claim that cloud services, transformations or dashboards have been deployed until they have actually been run and verified.
