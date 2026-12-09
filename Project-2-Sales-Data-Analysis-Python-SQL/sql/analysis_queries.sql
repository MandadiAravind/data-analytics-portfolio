-- 1. Overall sales KPIs
SELECT
    COUNT(DISTINCT invoiceno) AS total_orders,
    COUNT(DISTINCT customerid) AS known_customers,
    SUM(quantity) AS units_sold,
    ROUND(SUM(revenue), 2) AS total_revenue_gbp,
    ROUND(SUM(revenue) / NULLIF(COUNT(DISTINCT invoiceno), 0), 2) AS average_order_value_gbp
FROM online_retail_clean;

-- 2. Monthly revenue trend
SELECT
    DATE_TRUNC('month', invoicedate)::date AS sales_month,
    ROUND(SUM(revenue), 2) AS monthly_revenue_gbp,
    COUNT(DISTINCT invoiceno) AS total_orders
FROM online_retail_clean
GROUP BY 1
ORDER BY 1;

-- 3. Top 10 countries by revenue
SELECT
    country,
    ROUND(SUM(revenue), 2) AS revenue_gbp,
    COUNT(DISTINCT invoiceno) AS total_orders
FROM online_retail_clean
GROUP BY country
ORDER BY revenue_gbp DESC
LIMIT 10;

-- 4. Top 10 products by revenue
SELECT
    stockcode,
    MAX(description) AS product_description,
    SUM(quantity) AS units_sold,
    ROUND(SUM(revenue), 2) AS revenue_gbp
FROM online_retail_clean
GROUP BY stockcode
ORDER BY revenue_gbp DESC
LIMIT 10;

-- 5. Top 10 customers by lifetime revenue
SELECT
    customerid,
    COUNT(DISTINCT invoiceno) AS order_frequency,
    ROUND(SUM(revenue), 2) AS lifetime_revenue_gbp
FROM online_retail_clean
WHERE customerid IS NOT NULL
GROUP BY customerid
ORDER BY lifetime_revenue_gbp DESC
LIMIT 10;

-- 6. Revenue by day of week
SELECT
    TO_CHAR(invoicedate, 'Day') AS day_of_week,
    EXTRACT(ISODOW FROM invoicedate) AS day_number,
    ROUND(SUM(revenue), 2) AS revenue_gbp
FROM online_retail_clean
GROUP BY 1, 2
ORDER BY day_number;

-- 7. Product-level order count and average selling price
SELECT
    stockcode,
    MAX(description) AS product_description,
    COUNT(DISTINCT invoiceno) AS order_count,
    ROUND(AVG(unitprice), 2) AS average_unit_price_gbp
FROM online_retail_clean
GROUP BY stockcode
ORDER BY order_count DESC
LIMIT 20;
