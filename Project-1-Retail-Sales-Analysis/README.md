# Retail Sales Analysis and Power BI Dashboard

## Project Overview
This project explores the Sample Superstore retail dataset to understand sales performance and profitability across product categories, sub-categories, regions, customer segments, and shipping modes. The work includes data preparation and exploratory data analysis in Python, followed by an interactive Power BI dashboard.

## Dashboard Preview
![Superstore Sales and Profit Dashboard](Dashboard_screenshot.png)

## Business Problem
Retail teams need to understand where sales and profits are being generated, which product areas are losing money, and how discounting relates to profitability. This analysis uses the available order-level fields to surface those patterns.

## Tools and Technologies
- **Python:** data preparation and exploratory data analysis
- **Pandas and NumPy:** data manipulation and summary analysis
- **Matplotlib and Seaborn:** data visualization
- **Power BI and DAX:** KPI measures and interactive dashboard

## Dataset
The original dataset contains **9,994 records and 13 columns**. After the cleaning step, **9,977 records** were retained for analysis.

The 13 fields are:
- Ship Mode
- Segment
- Country
- City
- State
- Postal Code
- Region
- Category
- Sub-Category
- Sales
- Quantity
- Discount
- Profit

The dataset does not contain a Product Name field.

## Project Workflow

### 1. Data Cleaning and Preparation
- Checked the dataset for missing values and data quality issues.
- Reviewed duplicate records and prepared the data for analysis.
- Checked numerical fields and explored outliers.
- Prepared the cleaned dataset for further analysis.

### 2. Exploratory Data Analysis with Python
- Summarized sales, profit, quantity, and discount.
- Compared performance across categories, sub-categories, regions, and customer segments.
- Examined the relationship between discount and profit.
- Identified sub-categories with negative profit.

### 3. Power BI Dashboard
- Created KPI cards for Total Sales, Total Profit, Total Quantity, and Profit Margin.
- Built visuals to compare performance across categories, regions, segments, and sub-categories.
- Added slicers and filters for interactive exploration.
- Designed the dashboard to provide a consolidated view of sales and profitability.

## Key Business Insights

### Category Performance
| Category | Sales | Profit | Profit Margin |
|---|---:|---:|---:|
| Technology | 836,154.03 | 145,454.95 | 17.40% |
| Furniture | 741,306.31 | 18,421.81 | 2.49% |
| Office Supplies | 718,735.24 | 122,364.66 | 17.03% |

Technology generated the highest sales and profit among the three categories. Furniture had a much lower profit margin than the other categories.

### Regional Performance
- West generated the highest regional profit: **108,329.81**.
- Central generated the lowest regional profit: **39,655.88**.
- West had the highest regional profit margin at approximately **14.94%**.
- Central had the lowest regional profit margin at approximately **7.92%**.

### Customer Segment Performance
- Consumer generated the highest total sales: approximately **1.16 million**.
- Home Office had the highest profit margin among the three segments at approximately **14.04%**.

### Sub-Category Profitability
The following sub-categories recorded negative profit:
- Tables: **-17,725.48**
- Bookcases: **-3,472.56**
- Supplies: **-1,189.10**

These areas may require further review of pricing, costs, and discount policies.

### Discount and Profit
The correlation between discount and profit was approximately **-0.22**, indicating a negative relationship in this dataset. This is an association and does not, by itself, establish causation.

## Project Files
- [Power BI Dashboard (.pbix)](Superstore_Sales_Analysis.pbix)
- [Dashboard Screenshot](Dashboard_screenshot.png)
- [Dataset (CSV)](../data/SampleSuperstore.csv)

## How to Explore
1. Open the `Superstore_Sales_Analysis.pbix` file using Microsoft Power BI Desktop.
2. Use the dashboard slicers and filters to explore the available dimensions.
3. Refer to the sections above for the main findings from the Python analysis.

## Project Status
Python data cleaning and exploratory analysis completed. Power BI dashboard created.

## Author
**Mandadi Aravind**  
[GitHub Profile](https://github.com/MandadiAravind)
