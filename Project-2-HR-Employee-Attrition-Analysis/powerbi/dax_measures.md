# Power BI DAX Measures

Load `hr_employee_attrition_clean.csv`. Rename the table to **HR_Attrition** in Power BI if you want to use these measures without editing the table name.

```dax
Employee Count =
COUNTROWS(HR_Attrition)

Employees Left =
CALCULATE(
    COUNTROWS(HR_Attrition),
    HR_Attrition[Attrition] = "Yes"
)

Employees Stayed =
CALCULATE(
    COUNTROWS(HR_Attrition),
    HR_Attrition[Attrition] = "No"
)

Attrition Rate =
DIVIDE([Employees Left], [Employee Count], 0)

Retention Rate =
DIVIDE([Employees Stayed], [Employee Count], 0)

Average Monthly Income Units =
AVERAGE(HR_Attrition[MonthlyIncome])

Average Years at Company =
AVERAGE(HR_Attrition[YearsAtCompany])
```

Format Attrition Rate and Retention Rate as percentages. Do not add a currency symbol to MonthlyIncome because the source does not document a currency.

## Visual suggestions
- Cards: Employee Count, Employees Left, Attrition Rate, Retention Rate.
- Clustered bar: Attrition Rate by Department and JobRole.
- Donut: Employees Left vs Employees Stayed.
- Column chart: Attrition Rate by AgeGroup and TenureGroup.
- Bar/column: Attrition Rate by OverTime and BusinessTravel.
- Matrix: JobSatisfaction by WorkLifeBalance with employee count and attrition rate.

Add slicers for Department, JobRole, Gender, OverTime and BusinessTravel. Do not create time-series visuals; there is no date column.
