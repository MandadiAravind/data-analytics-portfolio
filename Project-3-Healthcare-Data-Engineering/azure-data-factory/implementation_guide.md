# Azure Data Factory Implementation Guide

> Planned implementation checklist. No Azure resources or ADF pipeline JSON are committed yet.

## Target flow

Synthetic CSV files -> Azure Data Lake Storage Gen2 (raw) -> Azure Data Factory Copy Activity -> Snowflake Bronze tables -> Snowflake SQL transformations -> Gold reporting views.

ADF is the orchestrator: it schedules and coordinates data movement. Snowflake performs the warehouse transformations.

## Prerequisites

- Azure subscription with a spending budget / alert configured.
- Azure Data Lake Storage Gen2 account.
- Azure Data Factory instance.
- Snowflake account and a role allowed to create the project database, schemas, tables and required integrations.
- Network and authentication configuration supported by the current ADF Snowflake connector.

## Build checklist

1. Create a storage account with hierarchical namespace enabled.
2. Create a container such as `healthcare` and a `raw/` folder.
3. Upload the five generated CSV files to the raw folder.
4. Create an Azure Data Factory instance.
5. Create and test a linked service for Azure Data Lake Storage Gen2.
6. Create and test a Snowflake linked service. Use the authentication method supported by the connector and your organization's security requirements; do not commit credentials.
7. Create datasets for each CSV source and matching Snowflake Bronze destination table.
8. Create a pipeline with Copy Activity for each source file/table.
9. Parameterize file names and destination table names where practical.
10. Add validation steps for row counts and required columns.
11. Add failure paths and logging; capture pipeline run IDs and error details without secrets or personal data.
12. Add a schedule trigger only after manual pipeline runs succeed.
13. Test reruns and duplicate handling before calling the pipeline incremental.

## Incremental loading design

For this synthetic snapshot, first implement a reliable full load. Then add an explicit source watermark or ingestion-batch timestamp and a repeatable merge strategy. Do not claim incremental loading until late-arriving rows, duplicate batches and reruns have been tested.

## Cost and security

- Review current Azure and Snowflake pricing before provisioning.
- Set a budget and alert; stop compute resources when not in use.
- Use least-privilege identities and secure credential storage.
- Never place account keys, passwords, tokens or private keys in GitHub.
- Use only synthetic data in this public portfolio project.
