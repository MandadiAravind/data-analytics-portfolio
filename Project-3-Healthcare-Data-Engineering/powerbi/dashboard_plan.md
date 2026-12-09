# Power BI Dashboard Plan

> Planning document only. A PBIX report has not yet been built.

## Page 1 - Operations overview

- Total appointments
- Completed appointments
- Cancellation rate
- No-show rate
- Admissions count
- Average length of stay

## Page 2 - Appointment operations

- Appointments by department
- Appointment status by department
- Appointments by date
- Slicers for department, city and status

## Page 3 - Admissions

- Admissions by department
- Average length of stay by department
- Length-of-stay distribution

## Page 4 - Billing operations

- Total billed amount
- Amount by payment status
- Billing amount by department (after defining a valid relationship through admissions)

## Modelling notes

- Use a date dimension for appointment, admission and billing dates where appropriate.
- Validate relationship cardinality before creating measures.
- Avoid implying clinical quality or patient outcomes from this operational sample.
- Show monetary values as generic numeric amounts unless a real currency is explicitly defined in the synthetic dataset.
