# Download and prepare the real UCI dataset

## Official download

Open the [UCI Diabetes 130-US Hospitals dataset page](https://archive.ics.uci.edu/dataset/296/diabetes), download the ZIP and extract it.

You need both files:
- `diabetic_data.csv` — encounter-level hospital records.
- `IDS_mapping.csv` — lookup descriptions for admission type, discharge disposition and admission source codes.

## Place the files locally

In the Project 3 folder, create:

```text
data/
└── raw/
    ├── diabetic_data.csv
    └── IDS_mapping.csv
```

Keep these original files unchanged. The repository ignores `data/raw/` and `data/processed/`; do not force-add the raw or processed patient-level data to public GitHub.

## Dataset facts

- 101,766 encounter records from 130 US hospitals and integrated delivery networks.
- Historical period: 1999–2008.
- 47 features plus identifiers and a readmission target in the source CSV.
- `readmitted` categories: `<30`, `>30`, and `NO`.
- License: CC BY 4.0. Cite Clore et al. (2014), UCI DOI 10.24432/C5230J.

## First local run

Open a terminal in the Project 3 folder and run:

```bash
python -m pip install -r requirements.txt
python src/profile_data.py
```

The profiling script displays the dataset dimensions, column names, first rows, missing markers and readmission categories. Read the output before cleaning.

Then run:

```bash
python src/prepare_data.py
python src/validate_data.py
python -m unittest discover -s tests -v
```

The cleaned file is written to `data/processed/encounters_clean.csv`. It is local-only and ignored by Git.

## Important concepts

- One row represents a hospital encounter, not one unique patient.
- `patient_nbr` may repeat. Do not remove repeated patient IDs.
- `encounter_id` identifies an encounter and should be unique.
- `?` is a missing-value marker in selected source fields; do not replace it with zero.
- `IDS_mapping.csv` contains multiple mapping sections. Inspect it before trying to load it as a regular one-header CSV.
- The dataset is historical and contains demographic and clinical fields. Use only for responsible, aggregate learning; do not attempt re-identification or make individual medical decisions.

## Attribution

Clore, J., Cios, K., DeShazo, J., & Strack, B. (2014). *Diabetes 130-US Hospitals for Years 1999–2008*. UCI Machine Learning Repository. https://doi.org/10.24432/C5230J.
