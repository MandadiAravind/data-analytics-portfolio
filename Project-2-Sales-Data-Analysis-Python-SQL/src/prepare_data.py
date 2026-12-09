"""Download and prepare the UCI Online Retail dataset.

Run from the Project-2-Sales-Data-Analysis-Python-SQL directory:
    python src/prepare_data.py
"""
from pathlib import Path
from urllib.request import urlretrieve
from zipfile import ZipFile

import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_DIR / "data" / "raw"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"
ZIP_PATH = RAW_DIR / "online-retail.zip"
DOWNLOAD_URL = "https://archive.ics.uci.edu/static/public/352/online+retail.zip"


def download_dataset():
    """Download and extract the original UCI workbook when needed."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    workbook = RAW_DIR / "Online Retail.xlsx"

    if not workbook.exists():
        print("Downloading the UCI Online Retail dataset...")
        urlretrieve(DOWNLOAD_URL, ZIP_PATH)
        with ZipFile(ZIP_PATH, "r") as archive:
            archive.extractall(RAW_DIR)

    if workbook.exists():
        return workbook

    workbooks = list(RAW_DIR.rglob("*.xlsx"))
    if not workbooks:
        raise FileNotFoundError("The downloaded ZIP did not contain an Excel workbook.")
    return workbooks[0]


def prepare_transactions(workbook_path):
    """Clean transaction rows and calculate revenue."""
    df = pd.read_excel(workbook_path)

    # Standardize column labels so the same names work in Python and SQL.
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    required = {
        "invoiceno", "stockcode", "description", "quantity",
        "invoicedate", "unitprice", "customerid", "country"
    }
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing expected columns: {sorted(missing)}")

    df["invoiceno"] = df["invoiceno"].astype("string").str.strip()
    df["stockcode"] = df["stockcode"].astype("string").str.strip()
    df["description"] = df["description"].astype("string").str.strip()
    df["country"] = df["country"].astype("string").str.strip()
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unitprice"] = pd.to_numeric(df["unitprice"], errors="coerce")
    df["invoicedate"] = pd.to_datetime(df["invoicedate"], errors="coerce")
    df["customerid"] = pd.to_numeric(df["customerid"], errors="coerce").astype("Int64")

    # Cancellation invoices are identified by an invoice number beginning with C.
    is_cancellation = df["invoiceno"].str.upper().str.startswith("C", na=False)
    valid_sales = (
        ~is_cancellation
        & df["quantity"].gt(0)
        & df["unitprice"].gt(0)
        & df["invoicedate"].notna()
        & df["stockcode"].notna()
    )
    clean = df.loc[valid_sales].copy()

    clean["revenue"] = clean["quantity"] * clean["unitprice"]
    clean = clean[
        [
            "invoiceno", "stockcode", "description", "quantity",
            "invoicedate", "unitprice", "customerid", "country", "revenue"
        ]
    ]
    clean = clean.drop_duplicates()
    return clean


def build_customer_rfm(clean):
    """Create a simple Recency, Frequency, Monetary summary per customer."""
    customer_rows = clean.dropna(subset=["customerid"]).copy()
    if customer_rows.empty:
        return pd.DataFrame(
            columns=["customerid", "recency_days", "frequency", "monetary"]
        )

    reference_date = customer_rows["invoicedate"].max().normalize() + pd.Timedelta(days=1)
    rfm = customer_rows.groupby("customerid").agg(
        last_purchase=("invoicedate", "max"),
        frequency=("invoiceno", "nunique"),
        monetary=("revenue", "sum"),
    )
    rfm["recency_days"] = (reference_date - rfm["last_purchase"].dt.normalize()).dt.days
    rfm = rfm.reset_index()
    return rfm[["customerid", "recency_days", "frequency", "monetary"]]


def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    workbook = download_dataset()
    clean = prepare_transactions(workbook)
    rfm = build_customer_rfm(clean)

    clean_path = PROCESSED_DIR / "online_retail_clean.csv"
    rfm_path = PROCESSED_DIR / "customer_rfm.csv"
    clean.to_csv(clean_path, index=False)
    rfm.to_csv(rfm_path, index=False)

    print(f"Original workbook: {workbook}")
    print(f"Clean transaction rows: {len(clean):,}")
    print(f"Unique invoices in cleaned sales: {clean['invoiceno'].nunique():,}")
    print(f"Customers included in RFM: {len(rfm):,}")
    print(f"Clean data saved to: {clean_path}")
    print(f"RFM data saved to: {rfm_path}")


if __name__ == "__main__":
    main()
