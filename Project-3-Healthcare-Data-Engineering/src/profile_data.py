"""Print a first profile of the downloaded UCI CSV."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "raw" / "diabetic_data.csv"


def main() -> None:
    if not SOURCE.exists():
        raise FileNotFoundError(
            f"Missing {SOURCE}. Follow docs/real_dataset_setup.md first."
        )

    data = pd.read_csv(SOURCE, dtype=str, low_memory=False)
    print("\n--- Dataset shape ---")
    print(f"Rows: {data.shape[0]:,} | Columns: {data.shape[1]}")
    print("\n--- First five rows ---")
    print(data.head().to_string())
    print("\n--- Missing-value markers (blank or '?') ---")
    missing = data.isna().sum() + data.eq("?").sum()
    print(missing[missing > 0].sort_values(ascending=False).to_string())
    print("\n--- Readmission categories ---")
    print(data["readmitted"].value_counts(dropna=False).to_string())


if __name__ == "__main__":
    main()
