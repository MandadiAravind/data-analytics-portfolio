"""Download, validate, clean and summarize the IBM HR attrition practice dataset."""

from pathlib import Path
from zipfile import ZipFile
from io import BytesIO

import numpy as np
import pandas as pd
import requests

PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_DIR / "data"
OUTPUT_DIR = PROJECT_DIR / "output"
DATASET_URL = (
    "https://www.kaggle.com/api/v1/datasets/download/"
    "pavansubhasht/ibm-hr-analytics-attrition-dataset"
)
CSV_NAME = "WA_Fn-UseC_-HR-Employee-Attrition.csv"
EXPECTED_ROWS = 1470
EXPECTED_COLUMNS = 35


def download_dataset() -> Path:
    """Download the Kaggle ZIP and extract only the expected CSV."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = DATA_DIR / CSV_NAME

    if csv_path.exists():
        print(f"Using existing dataset: {csv_path}")
        return csv_path

    print("Downloading the HR attrition dataset from Kaggle...")
    response = requests.get(DATASET_URL, timeout=60)
    response.raise_for_status()

    with ZipFile(BytesIO(response.content)) as archive:
        matching_files = [name for name in archive.namelist()
                          if Path(name).name == CSV_NAME]
        if not matching_files:
            raise FileNotFoundError(
                f"Could not find {CSV_NAME} in the downloaded ZIP."
            )
        csv_path.write_bytes(archive.read(matching_files[0]))

    return csv_path


def load_and_validate(csv_path: Path) -> pd.DataFrame:
    """Read the CSV and check its expected shape and required columns."""
    df = pd.read_csv(csv_path)

    if df.shape != (EXPECTED_ROWS, EXPECTED_COLUMNS):
        raise ValueError(
            f"Unexpected dataset shape {df.shape}; expected "
            f"({EXPECTED_ROWS}, {EXPECTED_COLUMNS}). Review the source file."
        )

    required_columns = {
        "EmployeeNumber", "Attrition", "Department", "JobRole",
        "OverTime", "Age", "YearsAtCompany", "JobSatisfaction",
        "WorkLifeBalance", "MonthlyIncome"
    }
    missing_columns = required_columns.difference(df.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    if not set(df["Attrition"].dropna().unique()).issubset({"Yes", "No"}):
        raise ValueError("Attrition contains values other than Yes/No.")

    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Remove identifier/constant fields and add analysis-friendly groups."""
    clean = df.copy()

    # These columns are not useful for group-level analysis:
    # EmployeeNumber is an identifier; the other three are constant fields.
    clean = clean.drop(
        columns=["EmployeeNumber", "EmployeeCount", "Over18", "StandardHours"]
    )

    clean["AttritionFlag"] = (clean["Attrition"] == "Yes").astype(int)
    clean["AgeGroup"] = pd.cut(
        clean["Age"],
        bins=[17, 25, 35, 45, 55, 100],
        labels=["18-25", "26-35", "36-45", "46-55", "56+"]
    )
    clean["TenureGroup"] = pd.cut(
        clean["YearsAtCompany"],
        bins=[-1, 1, 5, 10, 20, np.inf],
        labels=["0-1 years", "2-5 years", "6-10 years",
                "11-20 years", "20+ years"]
    )

    return clean


def summarize(df: pd.DataFrame) -> None:
    """Write reusable CSV summaries for Excel and Power BI."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    total = len(df)
    leavers = int(df["AttritionFlag"].sum())
    kpis = pd.DataFrame({
        "Metric": ["Employee Count", "Employees Left", "Employees Stayed",
                   "Attrition Rate", "Retention Rate"],
        "Value": [total, leavers, total - leavers,
                  leavers / total, (total - leavers) / total]
    })
    kpis.to_csv(OUTPUT_DIR / "overall_kpis.csv", index=False)

    group_specs = {
        "attrition_by_department.csv": "Department",
        "attrition_by_job_role.csv": "JobRole",
        "attrition_by_overtime.csv": "OverTime",
        "attrition_by_age_group.csv": "AgeGroup",
        "attrition_by_tenure_group.csv": "TenureGroup",
        "attrition_by_satisfaction.csv": "JobSatisfaction",
    }

    for filename, column in group_specs.items():
        summary = (
            df.groupby(column, observed=False)
              .agg(EmployeeCount=("AttritionFlag", "size"),
                   EmployeesLeft=("AttritionFlag", "sum"),
                   AttritionRate=("AttritionFlag", "mean"))
              .reset_index()
              .sort_values("AttritionRate", ascending=False)
        )
        summary.to_csv(OUTPUT_DIR / filename, index=False)


def main() -> None:
    csv_path = download_dataset()
    raw = load_and_validate(csv_path)

    print(f"Source shape: {raw.shape}")
    print(f"Missing values in source: {int(raw.isna().sum().sum())}")
    print(f"Duplicate rows in source: {int(raw.duplicated().sum())}")

    clean = clean_data(raw)
    clean.to_csv(DATA_DIR / "hr_employee_attrition_clean.csv", index=False)
    summarize(clean)

    print(f"Cleaned shape: {clean.shape}")
    print(f"Outputs saved in: {OUTPUT_DIR}")
    print("Preparation complete. Review the summaries before drawing conclusions.")


if __name__ == "__main__":
    main()
