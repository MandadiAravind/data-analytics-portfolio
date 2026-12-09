-- Create the table for the cleaned transaction CSV.
CREATE TABLE IF NOT EXISTS online_retail_clean (
    invoiceno   VARCHAR(20) NOT NULL,
    stockcode   VARCHAR(30),
    description TEXT,
    quantity    INTEGER NOT NULL,
    invoicedate TIMESTAMP NOT NULL,
    unitprice   NUMERIC(12, 2) NOT NULL,
    customerid  INTEGER,
    country     VARCHAR(100),
    revenue     NUMERIC(14, 2) NOT NULL
);

-- After creating the table, import:
-- data/processed/online_retail_clean.csv
-- using pgAdmin's Import/Export tool (CSV, header enabled, comma delimiter).
