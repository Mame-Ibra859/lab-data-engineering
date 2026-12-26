--- Generate a big orders table for cost experiments, with 1000 occurrences of each order_id
CREATE TABLE northwind_raw.orders_big_flat AS
SELECT t.*, DATE_SUB(CURRENT_DATE(), INTERVAL MOD(n, 55) DAY) AS order_date_demo
FROM northwind_raw.orders_staging AS t
CROSS JOIN UNNEST(GENERATE_ARRAY(1, 1000)) AS n;


--- Create a partitioned and clustered table for cost experiments
CREATE TABLE northwind_raw.orders_big
PARTITION BY order_date_demo
CLUSTER BY ship_country
AS SELECT * FROM northwind_raw.orders_big_flat;



-- requête 4 (sur orders_big_flat : pas de partition, tout est lu)
SELECT order_id, freight FROM northwind_raw.orders_big_flat
WHERE order_date_demo BETWEEN DATE_SUB(CURRENT_DATE(), INTERVAL 9 DAY) AND CURRENT_DATE();

-- requête 5 (sur orders_big : seules 10 partitions lues)
SELECT order_id, freight FROM northwind_raw.orders_big
WHERE order_date_demo BETWEEN DATE_SUB(CURRENT_DATE(), INTERVAL 9 DAY) AND CURRENT_DATE();

-- verif qvec LIMIT qui ne change rien en terme de consomation de ressources
SELECT order_id, freight FROM northwind_raw.orders_big_flat
WHERE order_date_demo BETWEEN DATE_SUB(CURRENT_DATE(), INTERVAL 9 DAY) AND CURRENT_DATE()
LIMIT 10;

---Teste clustering
SELECT order_id, freight FROM northwind_raw.orders_big
WHERE ship_country = 'France';

----
SELECT order_id, freight FROM northwind_raw.orders_big_flat
WHERE ship_country = 'France';