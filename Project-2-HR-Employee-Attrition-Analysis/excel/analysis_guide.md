# Excel Analysis Guide

Run `python src/prepare_data.py` first. Open the generated CSV summaries from the `output` folder in Excel.

## Suggested workbook sheets
1. **KPI Summary:** open `overall_kpis.csv`; format Attrition Rate and Retention Rate as percentages.
2. **Department:** use `attrition_by_department.csv`; create a horizontal bar chart of AttritionRate.
3. **Job Role:** use `attrition_by_job_role.csv`; sort by AttritionRate from highest to lowest.
4. **Overtime:** use `attrition_by_overtime.csv`; compare Yes and No groups.
5. **Age & Tenure:** use the age-group and tenure-group summaries; use column charts.
6. **Satisfaction:** use `attrition_by_satisfaction.csv`; create a PivotTable or matrix-style summary.

## Optional PivotTable exercise
Import `data/hr_employee_attrition_clean.csv` into Excel. Insert a PivotTable:
- Rows: Department
- Columns: Attrition
- Values: Count of Attrition
- Add Attrition Rate next to the PivotTable as Employees Left / Total Employees.

Repeat with JobRole, OverTime, AgeGroup and TenureGroup. Use clear labels and percentage formatting. Treat the results as descriptive associations, not causal conclusions.
