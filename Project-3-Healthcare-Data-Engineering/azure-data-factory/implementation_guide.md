# Azure Data Factory Implementation Guide

> This is the implementation guide and pipeline specification. The cloud resources and pipeline have not been deployed from this repository.

## 1. Target flow

Synthetic CSV files -> Azure Data Lake Storage Gen2 raw folder -> Azure Data Factory Copy Activities -> Snowflake BRONZE tables -> Snowflake SQL transformations -> GOLD reporting views.

## 2. Prerequisites

- Azure subscription with a budget and spending alerts configured.
- Storage account with hierarchical namespace enabled (ADLS Gen2).
- Azure Data Factory instance.
- Snowflake account, warehouse and role with required database/schema/table permissions.
- Network access and authentication supported by the current ADF Snowflake connector.

Check current Azure and Snowflake pricing before provisioning. Stop or delete resources when not practising.

## 3. Create the storage layout

Create a container named `healthcare` with this folder structure:

```text
healthcare/
└── raw/
    ├── patients.csv
    ├── doctors.csv
    ├── appointments.csv
    ├── admissions.csv
    └── billing.csv
```

Generate the files locally using the project Python script, then upload the five CSV files to the raw folder. Keep the source files unchanged.

## 4. Create linked services

In ADF Studio, open **Manage > Linked services > New**.

1. Create an Azure Data Lake Storage Gen2 linked service.
2. Prefer managed identity when supported and grant only the required storage permissions.
3. Create a Snowflake linked service using the connector and secure authentication method currently supported by your account.
4. Test each connection.
5. Never paste secrets into pipeline JSON or commit credentials to GitHub. Use Key Vault or the secure credential facility supported by the linked service.

## 5. Create datasets

Create a DelimitedText dataset for each source file. Configure:
- Linked service: ADLS Gen2.
- Container: `healthcare`.
- Folder: `raw`.
- File name: the corresponding CSV.
- First row as header: enabled.
- Column delimiter: comma.
- Encoding: UTF-8.

Create one Snowflake table dataset per Bronze target. Match each destination table to the column names and types defined in `../snowflake/01_database_and_schemas.sql`.

## 6. Build the pipeline

Create a pipeline named `PL_Healthcare_CSV_To_Snowflake`. Start with five explicit Copy Data activities so each source-to-target mapping is easy to inspect:

| Copy activity | Source dataset | Snowflake sink |
|---|---|---|
| CopyPatients | patients.csv | BRONZE.PATIENTS_RAW |
| CopyDoctors | doctors.csv | BRONZE.DOCTORS_RAW |
| CopyAppointments | appointments.csv | BRONZE.APPOINTMENTS_RAW |
| CopyAdmissions | admissions.csv | BRONZE.ADMISSIONS_RAW |
| CopyBilling | billing.csv | BRONZE.BILLING_RAW |

Use the Snowflake connector's supported sink write behavior. Map columns explicitly and ensure the load timestamp is populated by the Snowflake table default or a supported mapping. If the connector cannot use the default for an omitted column, add an explicit load timestamp mapping or adjust the landing design.

Add a Get Metadata activity before each copy to check file existence. Add failure paths that capture the pipeline run ID, activity name and error message. Do not log secrets or personal data.

See [pipeline design](pipeline_design.md) for the acceptance criteria.

## 7. First run: full load

1. Run the Snowflake setup script.
2. Trigger the ADF pipeline manually.
3. Confirm all five activities succeed.
4. Compare source file row counts with BRONZE table counts.
5. Run duplicate-key and null checks.
6. Run the Snowflake Silver/Gold transformation script.
7. Execute the referential-integrity checks and confirm they return zero rows.

Do not repeatedly append the same full snapshot. For a repeatable full load, clear/rebuild the target in a controlled way or use a batch-specific staging table before promotion.

## 8. Incremental load

The sample source is a static snapshot, so it does not naturally contain a trustworthy last-modified timestamp. For practice, create a second batch containing new IDs and a few changed records. Add a batch ID or source update timestamp and document the change rule.

After the initial full load and creation of Silver tables:
1. Create the Snowflake Streams using `snowflake/03_incremental_merge_pattern.sql` before the next ADF append batch.
2. Configure ADF to append the next batch to Bronze.
3. Run the Snowflake MERGE statements.
4. Check that new records are inserted and changed records are updated without duplicate business keys.
5. Re-run validation and reconcile counts.

Streams only capture changes after their creation. Test stream consumption and transaction behavior in your own Snowflake account before relying on it.

## 9. Scheduling and monitoring

Only after manual runs are reliable:
- Create a schedule trigger.
- Choose a suitable frequency for the demonstration.
- Monitor pipeline runs in ADF Monitor.
- Capture successful and failed run evidence.
- Record rows read/written, duration and run ID in a simple audit log.

## 10. Security and cost

- Use least-privilege managed identities or secure credentials.
- Do not commit secrets, keys or connection strings.
- Use synthetic data only.
- Set Azure budgets/alerts and stop compute when finished.
- Review current service pricing and connector documentation before deployment.
