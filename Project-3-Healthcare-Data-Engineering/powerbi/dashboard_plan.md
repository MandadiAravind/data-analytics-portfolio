# Power BI Dashboard Plan

> The report is planned but a PBIX file has not yet been created. Build it after the Snowflake Gold views have been validated.

## Data sources

Connect Power BI to Snowflake and import or DirectQuery the following views:
- `GOLD.APPOINTMENT_DAILY_SUMMARY`
- `GOLD.ADMISSION_SUMMARY`
- `GOLD.BILLING_SUMMARY`

For richer date and city filtering, create detailed Gold views or dimensions before building the report. The current summary views support the measures below but are not a complete star schema.

## Page 1 - Operations overview

Cards:
- Total appointments
- Completed appointments
- Appointment completion rate
- Cancellation rate
- No-show rate
- Total admissions
- Average length of stay

Visuals:
- Appointments by department
- Appointment status distribution
- Appointments by date

## Page 2 - Appointment operations

- Appointment count by department and status
- Daily appointment volume
- Completion, cancellation and no-show rates
- Slicers: date, department and status (where fields are available in the connected model)

## Page 3 - Admissions

- Admissions by department
- Average length of stay by department
- Admissions count and length-of-stay comparison

## Page 4 - Billing

- Total bills
- Total billed amount
- Amount by payment status
- Bill count by payment status

Amounts are generic numeric units. Do not add a currency symbol because the synthetic dataset does not define a currency.

## DAX

Use [measures.dax](measures.dax) as a starting point. The appointment Gold view is already aggregated, so the total appointment measure must SUM its `APPOINTMENT_COUNT` column. Validate each measure against SQL totals.

## Model and validation notes

- The three Gold views are separate aggregates. Avoid creating unsupported relationships between them.
- For a single integrated report with shared date and department slicers, build conformed Date and Department dimensions or additional detail-level Gold views.
- Validate relationship cardinality and measure totals against Snowflake.
- Do not imply clinical quality, diagnosis or patient outcomes from this operational sample.
