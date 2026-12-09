# Obtain the real UCI dataset

## Official download

Open the [UCI Diabetes 130-US Hospitals dataset page](https://archive.ics.uci.edu/dataset/296/diabetes).

Download the dataset ZIP and extract it. It contains:

- `diabetic_data.csv` — hospital encounter records.
- `IDS_mapping.csv` — lookup values for admission type, discharge disposition and admission source IDs.

## Put the files in the project

Inside `Project-3-Healthcare-Data-Engineering`, create this folder:

```text
data/
└── raw/
    ├── diabetic_data.csv
    └── IDS_mapping.csv
```

Do not rename the files yet. Do not upload these raw CSVs to GitHub. The repository's `.gitignore` should exclude `data/raw/`.

## Dataset facts

- 101,766 encounter records.
- Data from 130 US hospitals and integrated delivery networks.
- Historical period: 1999–2008.
- Main outcome: `readmitted`.
- UCI lists 47 features and notes demographic fields including age, gender and race.
- License: Creative Commons Attribution 4.0 (CC BY 4.0).

## What we will do after downloading

1. Open the CSV in a spreadsheet or Python and inspect the first few rows.
2. Understand the column names and what one row represents.
3. Check missing values, duplicates and special values such as `?`.
4. Use `IDS_mapping.csv` to interpret the three coded ID columns.
5. Only then design the Python cleaning steps and Snowflake tables.

## Citation

Clore, J., Cios, K., DeShazo, J., & Strack, B. (2014). *Diabetes 130-US Hospitals for Years 1999–2008*. UCI Machine Learning Repository. https://doi.org/10.24432/C5230J.
