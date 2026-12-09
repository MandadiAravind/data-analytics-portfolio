"""Clean the downloaded UCI encounter CSV into a local processed CSV.

Expected input: data/raw/diabetic_data.csv
Output:        data/processed/encounters_clean.csv
"""
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = PROJECT_ROOT / "data" / "raw" / "diabetic_data.csv"
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "encounters_clean.csv"

NUMERIC_COLUMNS = [
    "time_in_hospital", "num_lab_procedures", "num_procedures",
    "num_medications", "number_outpatient", "number_emergency",
    "number_inpatient", "number_diagnoses",
]


def clean_encounters(data: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy; keep source rows and columns otherwise intact."""
    cleaned = data.copy()
    cleaned.columns = [column.strip() for column in cleaned.columns]

    # In this source, '?' is a missing-value marker, not a real category.
    cleaned = cleaned.replace("?", pd.NA)

    # Encounter ID identifies a hospital visit; repeated patient_nbr is valid.
    if "encounter_id" in cleaned.columns:
        cleaned = cleaned.drop_duplicates(subset=["encounter_id"], keep="first")

    # Convert only measured count/day columns. IDs remain text identifiers.
    for column in NUMERIC_COLUMNS:
        if column in cleaned.columns:
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    return cleaned


def main() -> None:
    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {RAW_FILE}. Download and extract the UCI files first."
        )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    raw = pd.read_csv(RAW_FILE, dtype=str, low_memory=False)
    cleaned = clean_encounters(raw)
    cleaned.to_csv(OUTPUT_FILE, index=False)

    print(f"Source rows: {len(raw):,}")
    print(f"Clean rows:  {len(cleaned):,}")
    print(f"Removed duplicate encounter IDs: {len(raw) - len(cleaned):,}")
    print(f"Saved cleaned file: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
