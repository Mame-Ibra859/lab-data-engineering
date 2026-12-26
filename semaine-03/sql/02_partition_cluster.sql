CREATE TABLE northwind_raw.orders
PARTITION BY DATE_TRUNC(order_date, MONTH)
CLUSTER BY ship_country, customer_id

AS SELECT * FROM northwind_raw.orders_staging;
SELECT partition_id, total_rows
FROM northwind_raw.INFORMATION_SCHEMA.PARTITIONS
WHERE table_name = 'orders' ORDER BY partition_id;

--MODIFY THE EXPIRATION DATE OF THE PARTITION
ALTER SCHEMA northwind_raw
SET OPTIONS (
  default_table_expiration_days = 59,
  default_partition_expiration_days = 59
);

--- ATERNATIVE TO HAVE RECENT DATE BEFORE EXPIRATION DATE (THE DATE IN DATE IS AROUND 1996)
--- LAST 49 DAYS 
CREATE TABLE northwind_raw.orders
PARTITION BY order_date_demo
CLUSTER BY ship_country, customer_id
AS SELECT *, DATE_SUB(CURRENT_DATE(), INTERVAL MOD(order_id, 50) DAY) AS order_date_demo
FROM northwind_raw.orders_staging;