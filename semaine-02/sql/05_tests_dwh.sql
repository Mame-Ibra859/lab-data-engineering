--Meme nombre de lignes dans les deux tables
SELECT 'lignes_fact_egal_order_details' AS test,
       abs((SELECT count(*) FROM dwh.fact_sales)
         - (SELECT count(*) FROM public.order_details)) AS violations
UNION ALL
SELECT 'ca_fact_egal_source' AS test,
       (abs((
        SELECT sum(dwh.fact_sales.sales_amount) FROM dwh.fact_sales)
         - (SELECT sum(od.unit_price * od.quantity * (1 - od.discount)) 
                FROM public.order_details od
                    ))> 1)::int AS violations
UNION ALL
SELECT 'une_seule_version_courante_par_client' AS test,count(*) AS violations
FROM
        (SELECT customer_id
            FROM dwh.dim_customer
                GROUP BY customer_id
                    HAVING count(*) FILTER (WHERE is_current = TRUE) <> 1) AS t
UNION ALL
SELECT 'scd2_sans_trou_ni_chevauchement' AS test, count(*) AS violations
FROM (
    SELECT valid_from,
           LAG(valid_to) OVER (PARTITION BY customer_id ORDER BY valid_from) AS prev_valid_to
    FROM dwh.dim_customer
) t
WHERE prev_valid_to IS NOT NULL
  AND valid_from <> prev_valid_to
--Le principe du SCD 2 est que la fin d'une version est égale au début de la suivante. Il faut donc comparer le valid_from de la ligne avec le valid_to de la ligne précédente
--AVEC LAG si on a une valeur dans le partition, le precedent vaut NULL


UNION ALL
--Différence avec la premiere requete est que celle la verifie avec plus de rigueur la correspondance de chaque ligne et ne se fit pas seulement sur le nombre de lignes.
SELECT 'commandes_sans_ligne_de_fait' AS test, count(*) AS violations
FROM public.orders o
WHERE EXISTS(
    SELECT 1
    FROM public.order_details od
    WHERE od.order_id = o.order_id)
AND NOT EXISTS(
    SELECT 1
    FROM dwh.fact_sales f
    WHERE f.order_id = o.order_id)



UNION ALL
SELECT 'montant_negatif' AS test, count(*) AS violations
FROM dwh.fact_sales f
WHERE f.sales_amount < 0;