# Azure Data Factory Pipeline Design

> This is the implementation specification for the ADF build. The pipeline must be created and tested in the user's Azure subscription; no live Azure resources are deployed by this repository.

## Pipeline: PL_Healthcare_CSV_To_Snowflake

### Source files and destinations

| Source file in ADLS Gen2 | Snowflake Bronze destination |
|---|---|
| patients.csv | BRONZE.PATIENTS_RAW |
| doctors.csv | BRONZE.DOCTORS_RAW |
| appointments.csv | BRONZE.APPOINTMENTS_RAW |
| admissions.csv | BRONZE.ADMISSIONS_RAW |
| billing.csv | BRONZE.BILLING_RAW |

### Pipeline activities

1. **Get Metadata** - confirm the expected input file exists.
2. **If Condition** - continue only when the file exists; otherwise fail with a descriptive message.
3. **Copy Data** - copy the CSV from ADLS Gen2 into its matching Snowflake Bronze table.
4. **Stored Procedure / Script activity** - run the approved Snowflake validation step, if supported by the configured connector and account.
5. **On Success** - record file name, pipeline run ID, load time and rows copied in the audit log.
6. **On Failure** - capture the activity error and run ID; do not log credentials or personal data.

Implement one Copy Data activity per file first. Once each works, parameterize the source path and destination table to reduce duplication.

## Linked services and datasets

- Linked service: ADLS Gen2 using managed identity where supported.
- Linked service: Snowflake using a supported secure authentication method.
- Source dataset: DelimitedText with header row enabled, UTF-8 encoding and comma delimiter.
- Sink dataset: Snowflake table matching the Bronze table schema.
- Keep secrets in Azure Key Vault or the secure linked-service credential store. Never commit secrets to GitHub.

## Full load before incremental load

First build a repeatable full-load pipeline and verify source row counts against Snowflake. For repeatable full loads, truncate/reload the target in a controlled manner or load to a batch-specific landing table before promotion. Do not append the same source snapshot repeatedly.

For incremental loading, introduce a source change timestamp or immutable batch identifier, store the last successful watermark, and implement a tested MERGE/upsert strategy. This synthetic dataset is a static snapshot; incremental behavior must be simulated by adding a later batch with new or updated records. ADF schedule triggers alone do not make a pipeline incremental.

## Acceptance criteria

- All five files are detected and copied.
- Source and target row counts reconcile for each batch.
- Primary keys are unique after Silver deduplication.
- Appointment patient and doctor references resolve.
- Billing admission references resolve when populated.
- Failure path is demonstrated with a deliberately missing file.
- Re-running a full batch does not create duplicate Silver business keys.
- A successful run and a failed run are documented with screenshots.
