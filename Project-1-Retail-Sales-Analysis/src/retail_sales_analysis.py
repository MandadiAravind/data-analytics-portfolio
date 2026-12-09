"""Reproducible exploratory analysis for the Sample Superstore dataset."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = REPO_ROOT / "data" / "SampleSuperstore.csv"
OUTPUT_DIR = Path(__file__).resolve().parents[1] / "output"

REQUIRED_COLUMNS = [
    "Ship Mode", "Segment", "Country", "City", "State", "Postal Code",
    "Region", "Category", "Sub-Category", "Sales", "Quantity",
    "Discount", "Profit",
]
NUMERIC_COLUMNS = ["Postal Code", "Sales", "Quantity", "Discount", "Profit"]


def load_data() -> pd.DataFrame:
    """Load the source CSV and validate the expected 13-column structure."""
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")
    data = pd.read_csv(DATA_FILE)
    missing = sorted(set(REQUIRED_COLUMNS) - set(data.columns))
    if missing:
        raise ValueError(f"Dataset is missing expected columns: {missing}")
    data = data[REQUIRED_COLUMNS].copy()
    for column in NUMERIC_COLUMNS:
        data[column] = pd.to_numeric(data[column], errors="coerce")
    return data


def save_data_quality_audit(data: pd.DataFrame) -> None:
    """Save quality checks without silently dropping records."""
    audit = pd.DataFrame({
        "Check": ["Rows", "Columns", "Duplicate rows", "Missing cells"],
        "Result": [
            len(data), len(data.columns),
            int(data.duplicated().sum()), int(data.isna().sum().sum())
        ],
    })
    audit.to_csv(OUTPUT_DIR / "data_quality_audit.csv", index=False)
    data.isna().sum().rename("MissingValues").to_csv(
        OUTPUT_DIR / "missing_values_by_column.csv"
    )


def save_group_summary(data: pd.DataFrame, column: str, filename: str) -> pd.DataFrame:
    """Summarize sales, profit, quantity and aggregate profit margin."""
    summary = (
        data.groupby(column, dropna=False)
        .agg(
            OrderLines=("Sales", "size"),
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Quantity=("Quantity", "sum"),
        )
        .reset_index()
    )
    summary["Profit Margin"] = summary["Profit"].div(
        summary["Sales"].where(summary["Sales"].ne(0))
    )
    summary.to_csv(OUTPUT_DIR / filename, index=False)
    return summary


def save_charts(category: pd.DataFrame, region: pd.DataFrame,
                subcategory: pd.DataFrame) -> None:
    """Export charts for category sales, regional profit and low-profit areas."""
    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(9, 5))
    sns.barplot(data=category, x="Category", y="Sales", errorbar=None)
    plt.title("Sales by Category")
    plt.xlabel("")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "sales_by_category.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.barplot(data=region, x="Region", y="Profit", errorbar=None)
    plt.title("Profit by Region")
    plt.xlabel("")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "profit_by_region.png", dpi=160)
    plt.close()

    lowest = subcategory.sort_values("Profit").head(10)
    plt.figure(figsize=(9, 6))
    sns.barplot(data=lowest, y="Sub-Category", x="Profit", errorbar=None)
    plt.axvline(0, linewidth=1)
    plt.title("10 Lowest-Profit Sub-Categories")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "lowest_profit_subcategories.png", dpi=160)
    plt.close()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    data = load_data()
    print(f"Source shape: {data.shape}")
    print(data[NUMERIC_COLUMNS].describe())
    save_data_quality_audit(data)

    category = save_group_summary(data, "Category", "category_performance.csv")
    region = save_group_summary(data, "Region", "regional_performance.csv")
    save_group_summary(data, "Segment", "segment_performance.csv")
    subcategory = save_group_summary(data, "Sub-Category", "subcategory_performance.csv")

    correlation = data[["Discount", "Profit"]].corr().loc["Discount", "Profit"]
    pd.DataFrame({
        "Metric": ["Discount and Profit correlation"],
        "Value": [correlation],
    }).to_csv(OUTPUT_DIR / "discount_profit_correlation.csv", index=False)

    save_charts(category, region, subcategory)
    print(f"Discount-profit correlation: {correlation:.4f}")
    print(f"Outputs saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
