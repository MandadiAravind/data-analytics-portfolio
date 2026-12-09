# Azure Data Factory — UCI Diabetes Dataset

## Goal
Copy the two downloaded source files from Azure Data Lake Storage Gen2 into a Snowflake landing area. Python profiling and cleaning can be practised locally first; ADF orchestration is a separate cloud step.

## Source files
- `diabetic_data.csv`: 101,766 encounter records.
- `IDS_mapping.csv`: lookup text for coded admission, discharge and admission-source values. Inspect its layout before deciding how to ingest it; it is not a simple encounter table.

## Suggested ADLS layout
```text
healthcare-readmission/
  raw/uci-diabetes/diabetic_data.csv
  raw/uci-diabetes/IDS_mapping.csv
  processed/uci-diabetes/encounters_clean.csv
```

Do not commit source data or cloud credentials to GitHub.

## Build steps
1. Create an ADLS Gen2 storage account and a container, using budget controls.
2. Upload the two original UCI files to `raw/uci-diabetes/`.
3. Create an ADF linked service to ADLS Gen2 using managed identity where possible.
4. Create a Snowflake linked service using secure authentication; keep secrets in Key Vault or secure linked-service configuration.
5. Create delimited-text datasets for the raw CSV files. Inspect headers, delimiter, quote handling and encoding.
6. Create a pipeline named `PL_UCI_Diabetes_Load`.
7. Add Copy Activity for `diabetic_data.csv` into the Snowflake Bronze landing table. Map all source fields by name and preserve source strings.
8. Add a separate Copy Activity for `IDS_mapping.csv` only after inspecting its actual section/header layout. Do not assume it is a regular flat table.
9. Capture pipeline run ID, rows read, rows written, duration and errors.
10. Reconcile ADF output counts against the source and Snowflake Bronze counts.

## Operational guidance
The source is a fixed historical research extract, not a continuously arriving production feed. A scheduled incremental pipeline is an optional orchestration exercise, not a property of this dataset. Start with a one-time full load. Do not claim ADF has been deployed or run until you have real successful run evidence.
