# Retail Sales Analysis and Power BI Dashboard

## Project Overview
This project analyzes the Sample Superstore dataset to understand sales performance and profitability across product categories, sub-categories, regions, customer segments and shipping modes. Python is used for data-quality checks and exploratory analysis, and Power BI is used to present interactive business KPIs.

## Dashboard Preview
![Superstore Sales and Profit Dashboard](Dashboard_screenshot.png)

- [Open the Power BI dashboard (.pbix)](Superstore_Sales_Analysis.pbix)
- [View the dashboard screenshot](Dashboard_screenshot.png)

## Business Problem
Retail stakeholders need to understand which categories and regions contribute to sales and profit, where losses occur, and how discounting is associated with profitability. The analysis summarizes these patterns using the fields available in the dataset.

## Tools
- Python, Pandas and NumPy
- Matplotlib and Seaborn
- Power BI and DAX
- GitHub

## Dataset
- Repository file: [SampleSuperstore.csv](../data/SampleSuperstore.csv)
- Source shape: **9,994 rows × 13 columns**
- Previously prepared analysis dataset: **9,977 rows × 13 columns**
- The available fields are Ship Mode, Segment, Country, City, State, Postal Code, Region, Category, Sub-Category, Sales, Quantity, Discount and Profit.
- **There is no Product Name or Order Date column** in this version of the dataset.

See the [data dictionary](docs/data_dictionary.md) for field definitions and limitations.

## Workflow
1. Load and validate the 13 expected columns.
2. Review missing values, duplicate rows and numeric data quality.
3. Summarize sales, profit, quantity and aggregate profit margin.
4. Compare category, region, segment and sub-category performance.
5. Explore the relationship between discount and profit.
6. Present the main KPIs and comparisons in Power BI.

The reproducible script in this repository performs a data-quality audit and generates summaries from the source CSV. It does not silently delete rows. The earlier 9,977-row prepared analysis is reported separately; review the original notebook's cleaning decisions if you need to reproduce that exact row count.

## Run the Python Analysis
From the repository root:

```bash
cd Project-1-Retail-Sales-Analysis
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python src/retail_sales_analysis.py
```

The script creates an `output/` folder containing:
- Data-quality audit and missing-values report
- Category, regional, segment and sub-category summaries
- Discount-profit correlation summary
- Sales by category, profit by region and lowest-profit sub-category charts

## Power BI Dashboard
The dashboard file is included in this project. It contains KPI cards for Total Sales, Total Profit, Total Quantity and Profit Margin, plus category/region/segment/sub-category visuals and interactive slicers.

See [DAX measure definitions and visual guidance](powerbi/dax_measures.md). Use the slicers for Region, Category, Segment and Ship Mode to explore the report.

## Key Business Findings
The following findings are from the completed analysis previously documented for the 9,977-row prepared dataset. Amounts are shown in the dataset's numeric units.

### Category Performance

| Category | Sales | Profit | Profit Margin |
|---|---:|---:|---:|
| Technology | 836,154.03 | 145,454.95 | 17.40% |
| Furniture | 741,306.31 | 18,421.81 | 2.49% |
| Office Supplies | 718,735.24 | 122,364.66 | 17.03% |

Technology generated the highest sales and profit. Furniture had a substantially lower profit margin than the other categories.

### Regional Performance
- West generated the highest regional profit: **108,329.81**.
- Central generated the lowest regional profit: **39,655.88**.
- West had the highest regional profit margin: approximately **14.94%**.
- Central had the lowest regional profit margin: approximately **7.92%**.

### Customer Segment Performance
- Consumer generated the highest total sales: approximately **1.16 million**.
- Home Office had the highest profit margin among the three segments: approximately **14.04%**.

### Sub-Category Profitability
The following sub-categories recorded negative profit:
- Tables: **-17,725.48**
- Bookcases: **-3,472.56**
- Supplies: **-1,189.10**

These areas may warrant further review of discounting, pricing and costs.

### Discount and Profit
The discount-profit correlation was approximately **-0.22**, indicating a negative association in this dataset. Correlation does not establish causation.

## Project Files
```text
Project-1-Retail-Sales-Analysis/
├── README.md
├── requirements.txt
├── .gitignore
├── Dashboard_screenshot.png
├── Superstore_Sales_Analysis.pbix
├── src/
│   └── retail_sales_analysis.py
├── docs/
│   └── data_dictionary.md
├── powerbi/
│   └── dax_measures.md
└── output/                 # Generated locally; not committed
```

## Limitations
- The dataset contains no Order Date, so monthly or yearly trends cannot be analyzed.
- It contains no Product Name or customer identifier, so product-level or customer-level analysis is not possible.
- The dataset is a sample and should not be treated as a complete representation of an actual retailer.
- Discount-profit correlation is descriptive and does not prove a causal relationship.
- The 9,977-row cleaned dataset mentioned above should be linked to its exact cleaning notebook or script before claiming full reproducibility of that specific cleaning process.

## Author
**Mandadi Aravind**  
[GitHub Profile](https://github.com/MandadiAravind)
