INSERT INTO dwh.dim_employee (employee_id, full_name, title)
SELECT employee_id, first_name || ' ' || last_name, title
FROM public.employees;




INSERT INTO dwh.dim_product (product_id, product_name, category_name, discontinued)
SELECT product_id, product_name, category_name, (CASE WHEN discontinued = 1 THEN TRUE ELSE FALSE END)
FROM public.products 
    INNER JOIN public.categories 
        ON products.category_id = categories.category_id;




INSERT INTO dwh.dim_customer (customer_id, company_name, city, region, country, valid_from )
SELECT customer_id, company_name, city, region, country, DATE '1996-01-01' AS valid_from 
FROM public.customers;



INSERT INTO dwh.dim_date (date_key,full_date, year, quarter, month, month_name, day, iso_dow, day_name, is_weekend)
SELECT TO_CHAR(d, 'YYYYMMDD')::INT AS date_key,
       d AS full_date,
       EXTRACT(YEAR FROM d) AS year,
       EXTRACT(QUARTER FROM d) AS quarter,
       EXTRACT(MONTH FROM d) AS month,
       TO_CHAR(d, 'FMMonth') AS month_name,
       EXTRACT(DAY FROM d) AS day,
       EXTRACT(ISODOW FROM d) AS iso_dow,
       TO_CHAR(d, 'FMDay') AS day_name,
       EXTRACT(ISODOW FROM d) IN (6, 7) AS is_weekend
FROM generate_series(DATE '1996-01-01', DATE '1998-12-31', INTERVAL '1 day') AS d;