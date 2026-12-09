# HR Employee Attrition Analysis

## Project overview
An end-to-end HR analytics case study using Python, PostgreSQL, Excel and Power BI to understand which employee and workplace characteristics are associated with attrition.

**Business problem:** HR teams need a clear view of employee attrition and the segments where retention challenges may deserve further investigation.

## Dataset
- **Source:** [IBM HR Analytics Employee Attrition & Performance on Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)
- **Original size:** 1,470 employee records and 35 columns.
- **Nature:** Fictional practice data created by IBM data scientists. It is not IBM's actual workforce data and must not be presented as real company employee records.
- The file is a single snapshot with no date field. Do not create monthly or yearly attrition trends from it.
- The raw CSV is downloaded locally by the script and is not committed to this repository.

## Tools
Python (Pandas, NumPy), PostgreSQL, SQL, Excel, Power BI and DAX.

## Business questions
1. What are the overall employee count, leaver count and attrition rate?
2. Which departments and job roles have the highest attrition rates?
3. How does attrition differ between employees who work overtime and those who do not?
4. How does attrition vary by age group and tenure?
5. How are job satisfaction and work-life balance distributed for employees who left and stayed?
6. How do business travel and distance from home relate to attrition?
7. How do average income and job level compare between leavers and employees who stayed?

These are descriptive questions. Differences are associations in this fictional sample, not proof of cause and effect.

## Repository structure
```text
Project-2-HR-Employee-Attrition-Analysis/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── .gitkeep
├── output/
│   └── .gitkeep
├── src/
│   └── prepare_data.py
├── sql/
│   ├── schema.sql
│   └── analysis_queries.sql
├── powerbi/
│   └── dax_measures.md
└── excel/
    └── analysis_guide.md
```

## Run the Python preparation
From the repository root:

```bash
cd Project-2-HR-Employee-Attrition-Analysis
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python src/prepare_data.py
```

The script downloads the source ZIP from Kaggle, validates the expected file structure, performs basic quality checks, and creates:
- `data/hr_employee_attrition_clean.csv`
- `output/attrition_by_department.csv`
- `output/attrition_by_job_role.csv`
- `output/attrition_by_overtime.csv`
- `output/attrition_by_age_group.csv`
- `output/attrition_by_tenure_group.csv`
- `output/attrition_by_satisfaction.csv`
- `output/overall_kpis.csv`

## PostgreSQL analysis
1. Create a database, for example `hr_analytics`.
2. Run `sql/schema.sql` to create the employee table.
3. Import `data/hr_employee_attrition_clean.csv` into the table using pgAdmin's Import/Export tool or PostgreSQL `COPY`.
4. Run the questions in `sql/analysis_queries.sql`.

The SQL uses PostgreSQL syntax. The CSV header and SQL table columns are aligned.

## Excel analysis
Open the generated summary CSV files in Excel. Follow `excel/analysis_guide.md` to build PivotTables, percentage measures and charts. The Python outputs are intended as a reproducible starting point; complete the Excel workbook after running the pipeline.

## Power BI dashboard
Load `data/hr_employee_attrition_clean.csv` into Power BI and create the measures in `powerbi/dax_measures.md`.

Suggested report pages:
- **Overview:** employee count, attrition count, attrition rate, retention rate; attrition by department and job role.
- **Employee profile:** attrition by age group, gender, marital status and business travel.
- **Work & satisfaction:** overtime, job satisfaction, work-life balance and tenure.

Use slicers for Department, JobRole, Gender, OverTime and BusinessTravel. Avoid monthly trend visuals because the dataset has no date column.

## Important interpretation notes
- Attrition rate is the share of records marked `Yes` in this dataset.
- This is a fictional, cross-sectional practice dataset, not a live HR system.
- Do not interpret correlations or group differences as causal effects.
- Do not use this practice analysis to make decisions about real individual employees.
- Income fields have no documented currency in the source; show them as numeric units without adding a currency symbol.

## Data source credit
IBM HR Analytics Employee Attrition & Performance, distributed through Kaggle. The Kaggle dataset page describes it as fictional data created by IBM data scientists. Review the source page's current terms before redistributing the dataset. The raw data is not included in this repository.
