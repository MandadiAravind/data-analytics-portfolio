"""Clean the UCI encounter CSV while preserving source identifiers.

Input: data/raw/diabetic_data.csv
Output: data/processed/encounters_clean.csv
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "diabetic_data.csv"
OUTPUT_DIR = ROOT / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "encounters_clean.csv"

REQUIRED = {"encounter_id", "patient_nbr", "time_in_hospital", "readmitted"}
NUMERIC = [
    "time_in_hospital", "num_lab_procedures", "num_procedures",
    "num_medications", "number_outpatient", "number_emergency",
    "number_inpatient", "number_diagnoses",
]


def clean_encounters(data: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy; repeated patient IDs are intentionally retained."""
    result = data.copy()
    result.columns = [str(c).strip() for c in result.columns]
    missing = REQUIRED - set(result.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    # The source uses '?' as a missing marker in selected fields.
    result = result.replace("?", pd.NA)
    # One row represents an encounter; one patient may have many encounters.
    result = result.drop_duplicates(subset=["encounter_id"], keep="first")
    for column in NUMERIC:
        if column in result.columns:
            result[column] = pd.to_numeric(result[column], errors="coerce")
    return result


def main():
    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"Missing {RAW_FILE}. Download the UCI source files first."
        )
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    raw = pd.read_csv(RAW_FILE, dtype=str, low_memory=False)
    clean = clean_encounters(raw)
    clean.to_csv(OUTPUT_FILE, index=False)
    print(f"Rows in source: {len(raw):,}")
    print(f"Rows after cleaning: {len(clean):,}")
    print(f"Duplicate encounter IDs removed: {len(raw) - len(clean):,}")
    print(f"Saved: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
