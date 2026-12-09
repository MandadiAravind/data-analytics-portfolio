# Power BI DAX Measures

The following measures assume the imported table is named `SampleSuperstore`.

```dax
Total Sales =
SUM(SampleSuperstore[Sales])

Total Profit =
SUM(SampleSuperstore[Profit])

Total Quantity =
SUM(SampleSuperstore[Quantity])

Profit Margin =
DIVIDE([Total Profit], [Total Sales], 0)

Order Lines =
COUNTROWS(SampleSuperstore)

Average Discount =
AVERAGE(SampleSuperstore[Discount])
```

## Formatting
- Total Sales and Total Profit: currency format. Use the currency required by the project brief; do not imply the original data is INR.
- Total Quantity and Order Lines: whole number.
- Profit Margin and Average Discount: percentage.
- For Profit Margin, use the measure above (total profit divided by total sales), not the average of individual row-level ratios.

## Suggested interactions
Use slicers for Region, Category, Segment and Ship Mode. Confirm that all visuals respond to the slicers and that totals reconcile with the source data.

## Visual checklist
- KPI cards: Total Sales, Total Profit, Total Quantity and Profit Margin.
- Sales and profit by Category.
- Profit by Region.
- Sales/profit by Segment.
- Profit by Sub-Category, with the zero-profit line visible to identify loss-making areas.
- Optional: Sales and Profit by Ship Mode.

Avoid time-series visuals: the 13-column dataset in this repository has no Order Date column.
