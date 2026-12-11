##Les 5 produits les plus vendus de chaque catégorie (row_number ou rank)

WITH table1 as  
   (
   SELECT p.category_id as category_id,c.category_name as category_name, od.product_id as product_id, p.product_name as product_name, SUM(od.quantity) as total_quantity
    FROM order_details od, products p, categories c
        WHERE 
            od.product_id = p.product_id and  
            c.category_id = p.category_id
        GROUP BY p.category_id, od.product_id,c.category_name,p.product_name 
        ORDER BY p.category_id
   )
SELECT *
FROM ( 
    SELECT category_id,product_id, 
            ROW_NUMBER() OVER( PARTITION BY category_id
                                ORDER BY total_quantity DESC
                                ) as rn
        FROM table1 t
    )
WHERE rn <=5
ORDER BY category_id;


### Le chiffre daffaires par mois et le cumul depuis le début (sum() over).

WITH table1 as  
   (
   SELECT 
        TO_CHAR(o.order_date,'YYYY-MM') as mois,
        SUM(od.quantity*od.unit_price*(1-od.discount)) as chiffre_aff

    FROM order_details od, products p, categories c, orders o
        WHERE 
            od.product_id = p.product_id and  
            od.order_id = o.order_id
        GROUP BY TO_CHAR(o.order_date,'YYYY-MM')
   )

SELECT mois, chiffre_aff,sum(chiffre_aff) OVER( ORDER BY mois) as cumul
    FROM table1
            ORDER BY mois;

#NOTE## ORDER BY DANS UN OVER fait une partition ordonnné du début jusqu'a la ligne concernée


###3. Le chiffre d'affaires de chaque mois comparé au mois précédent, en pourcentage (lag)

WITH table1 as  
   (
   SELECT 
        TO_CHAR(o.order_date,'YYYY-MM') as mois,
        SUM(od.quantity*od.unit_price*(1-od.discount)) as chiffre_aff

    FROM order_details od, products p, categories c, orders o
        WHERE 
            od.product_id = p.product_id and  
            od.order_id = o.order_id
        GROUP BY TO_CHAR(o.order_date,'YYYY-MM')
   ),

 table2 as (
    SELECT mois, chiffre_aff,
            LAG(chiffre_aff) OVER( ORDER BY mois) as ca_mois_prec
    FROM table1
            ORDER BY mois
)

SELECT mois, chiffre_aff, ca_mois_prec, (chiffre_aff-ca_mois_prec)*100/ca_mois_prec as augmentation
        FROM table2;

## La part de chaque client dans le chiffre d affaires total.


WITH table1 as  
   (
   SELECT  o.customer_id as customer_id,c.company_name as company_name,
        SUM(od.quantity*od.unit_price*(1-od.discount)) as chiffre_aff

    FROM order_details od, orders o, customers c
        WHERE 
            od.order_id = o.order_id and
            c.customer_id= o.customer_id
        GROUP BY o.customer_id,c.company_name
   )

   SELECT customer_id,company_name,chiffre_aff, (chiffre_aff*100/sum(chiffre_aff) over()) as per
    FROM table1;

##Note: la fonction over() se ratache a la dernier fonction. Dans ce cas il concerne seulement le sum
##C'est ce qui permet d'avoir la somme total et la valeur dans une meme ligne; Le group by ne marcherait pas




##Les clients dont le panier moyen dépasse la moyenne générale (CTE)
WITH table1 as  
   (
   SELECT  o.customer_id as customer_id,c.company_name as company_name,
        SUM(od.quantity*od.unit_price*(1-od.discount))/count(DISTINCT o.order_id) as moy_chiffre_aff

    FROM order_details od, orders o, customers c
        WHERE 
            od.order_id = o.order_id and
            c.customer_id= o.customer_id
        GROUP BY o.customer_id,c.company_name
   )

  SELECT *
        FROM
            (SELECT customer_id,company_name,moy_chiffre_aff, (moy_chiffre_aff- avg(moy_chiffre_aff) over()) as val
                FROM table1
            )
        WHERE val > 0;

### IL faut bien voir le count(DISTINCT o.order_id)


###Les clients sans aucune commande 

   SELECT c.company_name
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.customer_id IS NULL;


###Le meilleur vendeur de chaque année (CTE + classement).


WITH table1 as  
   (
   SELECT 
        TO_CHAR(o.order_date,'YYYY') as year,
         o.employee_id as employee_id,
         e.first_name as first_name,
         e.last_name as  last_name,
        SUM(od.quantity*od.unit_price*(1-od.discount)) as chiffre_aff

    FROM order_details od, employees e, orders o
        WHERE 
            od.order_id = o.order_id and
            e.employee_id= o.employee_id
        GROUP BY TO_CHAR(o.order_date,'YYYY'), o.employee_id,e.first_name,e.last_name
   )

SELECT year, first_name,last_name,chiffre_aff
    FROM (
        SELECT year,employee_id,first_name,last_name,chiffre_aff,ROW_NUMBER() OVER( 
            PARTITION BY year
            ORDER BY chiffre_aff DESC ) as rn
        FROM table1
    )
    WHERE rn = 1;