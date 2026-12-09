# Sales Data Analysis using Python and SQL

## Project Overview
This project analyzes the UCI Online Retail transaction dataset to understand sales performance, product demand, customer purchasing behavior, and geographic revenue patterns. Python is used for data preparation and customer-level feature creation; PostgreSQL is used to answer business questions with SQL.

## Dataset
- **Source:** [UCI Machine Learning Repository – Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail)
- **Original size:** 541,909 transaction-line records
- **Period:** 1 December 2010 to 9 December 2011
- **Currency:** British pounds (GBP)
- **License:** CC BY 4.0

The dataset contains invoice number, product code and description, quantity, invoice date, unit price, customer ID, and country. The original workbook is downloaded by the Python script and is not committed to this repository.

## Tools
- Python
- Pandas
- PostgreSQL
- SQL

## Project Workflow
1. Download the original dataset from UCI.
2. Inspect data types and missing values.
3. Standardize column names and data types.
4. Exclude cancellation invoices and rows with non-positive quantities or prices from the positive-sales analysis.
5. Calculate line revenue as quantity multiplied by unit price.
6. Export the cleaned transaction data and customer RFM summary.
7. Load the cleaned transactions into PostgreSQL.
8. Use SQL to analyze monthly revenue, country performance, product demand, and customer value.

Customer IDs are retained as nullable values in the transaction output. Customer-level RFM analysis uses only records with a known customer ID.

## Repository Contents
```text
Project-2-Sales-Data-Analysis-Python-SQL/
├── README.md
├── requirements.txt
├── .gitignore
├── src/
│   └── prepare_data.py
└── sql/
    ├── schema.sql
    └── analysis_queries.sql
```

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Prepare the data
Run from this project folder:
```bash
python src/prepare_data.py
```

The script downloads the UCI workbook into `data/raw/` and writes:
- `data/processed/online_retail_clean.csv`
- `data/processed/customer_rfm.csv`

### 3. Create the PostgreSQL table
Open pgAdmin or psql and run `sql/schema.sql`.

### 4. Load the cleaned CSV
Use pgAdmin's Import/Export tool to import `data/processed/online_retail_clean.csv` into the `online_retail_clean` table. Keep the header option enabled and use comma as the delimiter.

### 5. Run the SQL analysis
Run the queries in `sql/analysis_queries.sql` against the imported table.

## Business Questions
- How does revenue change month by month?
- Which countries contribute the most revenue?
- Which products generate the highest sales?
- What is the average order value?
- Which customers have the highest recency, frequency, and monetary value?

## Important Notes
- Revenue is calculated in the dataset's original currency (GBP); it is not converted to INR or USD.
- Cancellation invoices and non-positive quantity/price rows are excluded from the positive-sales dataset. These records can represent returns or cancellations and should not be treated as ordinary sales.
- No findings or performance figures are claimed here before the pipeline and SQL queries have been run.

## Dataset Attribution
Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5BW33. Licensed under CC BY 4.0.
