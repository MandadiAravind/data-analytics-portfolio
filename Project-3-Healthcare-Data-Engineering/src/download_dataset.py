"""Download and extract the official UCI Diabetes 130-US Hospitals dataset."""

from pathlib import Path
from urllib.request import urlretrieve
from zipfile import ZipFile

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
ZIP_PATH = RAW_DIR / "diabetes_dataset.zip"
DATASET_URL = (
    "https://archive.ics.uci.edu/static/public/296/"
    "diabetes+130-us-hospitals-for-years-1999-2008.zip"
)

RAW_DIR.mkdir(parents=True, exist_ok=True)

if not (RAW_DIR / "diabetic_data.csv").exists():
    print("Downloading the official UCI dataset...")
    urlretrieve(DATASET_URL, ZIP_PATH)

    print("Extracting the CSV files...")
    with ZipFile(ZIP_PATH, "r") as archive:
        archive.extract("diabetic_data.csv", RAW_DIR)
        archive.extract("IDS_mapping.csv", RAW_DIR)

    ZIP_PATH.unlink()
    print("Dataset files are ready in data/raw/")
else:
    print("diabetic_data.csv already exists in data/raw/. Nothing to download.")
