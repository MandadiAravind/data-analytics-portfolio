# ADF Pipeline Design — UCI Diabetes 130-US Hospitals

## Pipeline
`PL_UCI_Diabetes_Load`

## Data flow
```text
UCI ZIP (downloaded manually)
  -> ADLS Gen2 raw/uci-diabetes/
  -> ADF Copy Activity
  -> Snowflake BRONZE.DIABETIC_ENCOUNTERS
  -> Snowflake SILVER.ENCOUNTERS
  -> Snowflake GOLD reporting views
  -> Power BI
```

## Activities
| Order | Activity | Purpose |
|---|---|---|
| 1 | Get Metadata | Confirm source file exists and capture size |
| 2 | Copy Data | Copy diabetic_data.csv to Snowflake Bronze |
| 3 | Copy Data (separate) | Ingest IDS_mapping.csv after inspecting its layout |
| 4 | Validation step | Compare rows read/written and fail on unexpected count mismatch |
| 5 | Logging | Record run ID, source name, timestamps, counts and status |

## Acceptance criteria (to verify during implementation)
- Both source files are present in the raw ADLS path.
- Encounter CSV header is recognised correctly and all source columns are mapped.
- No credentials are stored in the repository.
- Source and Bronze row counts reconcile.
- Failed copies produce visible error details.
- The run can be repeated without unintentionally duplicating encounter IDs.

## Scope note
The public UCI extract is a static historical dataset. The design begins with a full load. Incremental scheduling is a simulated technical extension only; it is not a real ongoing source feed.
