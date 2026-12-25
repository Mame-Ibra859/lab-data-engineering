-- le chiffre d'affaires par année et par catégorie
SELECT p.category_name, d.year, ROUND(SUM(f.sales_amount), 2) AS total_sales
    FROM dwh.fact_sales f
        JOIN dwh.dim_product p ON f.product_key = p.product_key
        JOIN dwh.dim_date d ON f.date_key = d.date_key
    GROUP BY p.category_name, d.year
    ORDER BY p.category_name, d.year;


-- le chiffre d'affaires par pays du client
SELECT  c.country, ROUND(SUM(f.sales_amount), 2) AS total_sales
FROM dwh.fact_sales f
JOIN dwh.dim_customer c ON f.customer_key = c.customer_key
GROUP BY c.country
ORDER BY  c.country ;