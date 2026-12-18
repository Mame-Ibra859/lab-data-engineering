TRUNCATE dwh.fact_sales; -- Ajouté pour le teste du SCD2
INSERT INTO dwh.fact_sales (order_id, customer_key, employee_key, product_key, date_key, quantity, unit_price, discount, sales_amount)
SELECT 
    o.order_id,
    c.customer_key,
    e.employee_key,
    p.product_key,
    d.date_key,
    od.quantity,
    od.unit_price,
    od.discount,
   ROUND ((od.unit_price * od.quantity * (1 - od.discount))::numeric, 2) AS sales_amount
FROM public.orders o
JOIN dwh.dim_customer c ON o.customer_id = c.customer_id
    AND o.order_date >= c.valid_from
    AND o.order_date < c.valid_to
JOIN dwh.dim_employee e ON o.employee_id = e.employee_id
JOIN public.order_details od ON o.order_id = od.order_id
JOIN dwh.dim_product p ON od.product_id = p.product_id
JOIN dwh.dim_date d ON o.order_date = d.full_date;


--Verification du nombre de lignes insérées dans la table fact_sales
-- SELECT count(*) FROM dwh.fact_sales;      -- doit égaler order_details (2 155 en standard)
-- SELECT count(*) FROM public.order_details;