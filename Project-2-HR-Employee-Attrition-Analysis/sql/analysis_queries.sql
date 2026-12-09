-- 1. Overall headcount, leavers and attrition rate
SELECT COUNT(*) AS employee_count,
       SUM(attrition_flag) AS employees_left,
       ROUND(100.0 * AVG(attrition_flag), 2) AS attrition_rate_pct
FROM hr_employee_attrition;

-- 2. Attrition by department
SELECT department, COUNT(*) AS employee_count,
       SUM(attrition_flag) AS employees_left,
       ROUND(100.0 * AVG(attrition_flag), 2) AS attrition_rate_pct
FROM hr_employee_attrition
GROUP BY department
ORDER BY attrition_rate_pct DESC;

-- 3. Attrition by job role
SELECT job_role, COUNT(*) AS employee_count,
       SUM(attrition_flag) AS employees_left,
       ROUND(100.0 * AVG(attrition_flag), 2) AS attrition_rate_pct
FROM hr_employee_attrition
GROUP BY job_role
ORDER BY attrition_rate_pct DESC;

-- 4. Compare overtime groups
SELECT overtime, COUNT(*) AS employee_count,
       SUM(attrition_flag) AS employees_left,
       ROUND(100.0 * AVG(attrition_flag), 2) AS attrition_rate_pct
FROM hr_employee_attrition
GROUP BY overtime
ORDER BY attrition_rate_pct DESC;

-- 5. Attrition by age band
SELECT age_group, COUNT(*) AS employee_count,
       SUM(attrition_flag) AS employees_left,
       ROUND(100.0 * AVG(attrition_flag), 2) AS attrition_rate_pct
FROM hr_employee_attrition
GROUP BY age_group
ORDER BY age_group;

-- 6. Attrition by tenure band
SELECT tenure_group, COUNT(*) AS employee_count,
       SUM(attrition_flag) AS employees_left,
       ROUND(100.0 * AVG(attrition_flag), 2) AS attrition_rate_pct
FROM hr_employee_attrition
GROUP BY tenure_group
ORDER BY tenure_group;

-- 7. Job satisfaction and work-life balance
SELECT job_satisfaction, work_life_balance,
       COUNT(*) AS employee_count,
       SUM(attrition_flag) AS employees_left,
       ROUND(100.0 * AVG(attrition_flag), 2) AS attrition_rate_pct
FROM hr_employee_attrition
GROUP BY job_satisfaction, work_life_balance
ORDER BY job_satisfaction, work_life_balance;

-- 8. Average income by attrition status (source does not document currency)
SELECT attrition,
       ROUND(AVG(monthly_income), 2) AS avg_monthly_income_units,
       ROUND(AVG(years_at_company), 2) AS avg_years_at_company
FROM hr_employee_attrition
GROUP BY attrition;

-- 9. Business travel and attrition
SELECT business_travel, COUNT(*) AS employee_count,
       ROUND(100.0 * AVG(attrition_flag), 2) AS attrition_rate_pct
FROM hr_employee_attrition
GROUP BY business_travel
ORDER BY attrition_rate_pct DESC;

-- 10. Use a window function to rank job roles by attrition rate
SELECT job_role, attrition_rate_pct,
       DENSE_RANK() OVER (ORDER BY attrition_rate_pct DESC) AS attrition_rank
FROM (
    SELECT job_role,
           ROUND(100.0 * AVG(attrition_flag), 2) AS attrition_rate_pct
    FROM hr_employee_attrition
    GROUP BY job_role
) AS role_rates
ORDER BY attrition_rank, job_role;
