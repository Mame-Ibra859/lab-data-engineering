UPDATE public.customers SET city = 'Lyon', postal_code = '69004' WHERE customer_id = 'VINET';

UPDATE dwh.dim_customer
SET valid_to = DATE '1997-01-01', is_current = FALSE
WHERE customer_id = 'VINET' AND is_current = TRUE;

INSERT INTO dwh.dim_customer (customer_id, company_name, city, region, country, valid_from)
SELECT customer_id, company_name, city, region, country, DATE '1997-01-01' AS valid_from
FROM public.customers
WHERE customer_id = 'VINET';

--VERIFICATION
-- SELECT dc.city, count(*)
-- FROM dwh.fact_sales f
-- JOIN dwh.dim_customer dc USING (customer_key)
-- WHERE dc.customer_id = 'VINET'
-- GROUP BY dc.city;