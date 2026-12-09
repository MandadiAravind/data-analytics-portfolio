# Sample Superstore Data Dictionary

The repository dataset contains 13 fields. It does **not** contain a Product Name or Order Date field.

| Column | Meaning | Type / notes |
|---|---|---|
| Ship Mode | Shipping service used for the order line | Category |
| Segment | Customer segment | Category |
| Country | Country recorded in the dataset | Category; this file contains United States |
| City | Customer/order city | Text |
| State | Customer/order state | Text |
| Postal Code | Postal/ZIP code | Numeric; may have missing values |
| Region | Sales region | Category |
| Category | Broad product category | Furniture, Office Supplies, Technology |
| Sub-Category | Product sub-category | Category |
| Sales | Sales amount for the order line | Numeric |
| Quantity | Number of units | Numeric |
| Discount | Discount value/rate recorded for the order line | Numeric |
| Profit | Profit amount for the order line | Numeric |

## Data grain
Each row represents a transaction/order line, not a unique customer or a product master record. The dataset does not include customer name/ID, product name, order date, or a reliable order identifier in this 13-column version.

## Interpretation
- Profit margin = total Profit / total Sales for the selected group.
- Aggregated profit margin should be calculated from summed profit and summed sales, not by taking an unweighted average of row-level margins.
- Discount-profit correlation is descriptive and does not establish that discounts caused a change in profit.
- Missing Postal Code values should be documented and handled according to the analysis requirement; do not assume they mean zero.
