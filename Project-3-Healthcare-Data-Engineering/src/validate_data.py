"""Validate the cleaned UCI encounter CSV."""
from pathlib import Path
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CLEAN_FILE = ROOT / "data" / "processed" / "encounters_clean.csv"
REQUIRED = {"encounter_id", "patient_nbr", "time_in_hospital", "readmitted"}
ALLOWED_READMISSION = {"<30", ">30", "NO"}


def validate(data: pd.DataFrame) -> list[str]:
    errors = []
    missing = REQUIRED - set(data.columns)
    if missing:
        return [f"Missing required columns: {sorted(missing)}"]
    if data["encounter_id"].isna().any() or data["encounter_id"].astype(str).str.strip().eq("").any():
        errors.append("Encounter IDs contain blank values.")
    if data["encounter_id"].duplicated().any():
        errors.append("Encounter IDs are not unique.")
    if data["patient_nbr"].isna().any():
        errors.append("Patient identifiers contain missing values.")
    invalid = set(data["readmitted"].dropna().unique()) - ALLOWED_READMISSION
    if invalid:
        errors.append(f"Unexpected readmission categories: {sorted(invalid)}")
    stay = pd.to_numeric(data["time_in_hospital"], errors="coerce")
    if stay.isna().any() or (stay <= 0).any():
        errors.append("Hospital stay must contain positive numeric values.")
    return errors


def main() -> int:
    if not CLEAN_FILE.exists():
        print(f"Missing {CLEAN_FILE}. Run python src/prepare_data.py first.")
        return 1
    data = pd.read_csv(CLEAN_FILE, dtype={"encounter_id": str, "patient_nbr": str})
    errors = validate(data)
    print(f"Encounter rows checked: {len(data):,}")
    print(f"Unique patients: {data['patient_nbr'].nunique():,}")
    if errors:
        print("FAILED")
        for item in errors:
            print(f"- {item}")
        return 1
    print("PASSED: identifier, readmission and hospital-stay checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
