
EXPLAIN (ANALYZE, BUFFERS)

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


--                                                                    QUERY PLAN
-- ------------------------------------------------------------------------------------------------------------------------------------------------
--  Subquery Scan on unnamed_subquery  (cost=313.89..383.93 rows=11 width=136)
--    Filter: (unnamed_subquery.rn = 1)
--    ->  WindowAgg  (cost=313.89..356.99 rows=2155 width=146)
--          Run Condition: (row_number() OVER (?) <= 1)
--          ->  Sort  (cost=313.89..319.28 rows=2155 width=136)
--                Sort Key: table1.year, table1.chiffre_aff DESC
--                ->  Subquery Scan on table1  (cost=140.70..194.57 rows=2155 width=136)
--                      ->  HashAggregate  (cost=140.70..173.02 rows=2155 width=138)
--                            Group Key: to_char((o.order_date)::timestamp with time zone, 'YYYY'::text), o.employee_id, e.first_name, e.last_name
--                            ->  Hash Join  (cost=33.88..92.21 rows=2155 width=140)
--                                  Hash Cond: (o.employee_id = e.employee_id)
--                                  ->  Hash Join  (cost=32.67..71.92 rows=2155 width=16)
--                                        Hash Cond: (od.order_id = o.order_id)
--                                        ->  Seq Scan on order_details od  (cost=0.00..33.55 rows=2155 width=12)
--                                        ->  Hash  (cost=22.30..22.30 rows=830 width=8)
--                                              ->  Seq Scan on orders o  (cost=0.00..22.30 rows=830 width=8)
--                                  ->  Hash  (cost=1.09..1.09 rows=9 width=98)
--                                        ->  Seq Scan on employees e  (cost=0.00..1.09 rows=9 width=98)
-- (18 rows)



  ->  WindowAgg  (cost=313.89..356.99 rows=2155 width=146) (actual time=2.604..2.611 rows=3 loops=1)
         Run Condition: (row_number() OVER (?) <= 1)
         Buffers: shared hit=27
         ->  Sort  (cost=313.89..319.28 rows=2155 width=136) (actual time=2.600..2.603 rows=27 loops=1)
               Sort Key: table1.year, table1.chiffre_aff DESC
               Sort Method: quicksort  Memory: 26kB
               Buffers: shared hit=27
               ->  Subquery Scan on table1  (cost=140.70..194.57 rows=2155 width=136) (actual time=2.574..2.586 rows=27 loops=1)
                     Buffers: shared hit=27
                     ->  HashAggregate  (cost=140.70..173.02 rows=2155 width=138) (actual time=2.574..2.584 rows=27 loops=1)
                           Group Key: to_char((o.order_date)::timestamp with time zone, 'YYYY'::text), o.employee_id, e.first_name, e.last_name
                           Batches: 1  Memory Usage: 121kB
                           Buffers: shared hit=27
                           ->  Hash Join  (cost=33.88..92.21 rows=2155 width=140) (actual time=0.331..1.835 rows=2155 loops=1)
                                 Hash Cond: (o.employee_id = e.employee_id)
                                 Buffers: shared hit=27
                                 ->  Hash Join  (cost=32.67..71.92 rows=2155 width=16) (actual time=0.306..0.932 rows=2155 loops=1)
                                       Hash Cond: (od.order_id = o.order_id)
                                       Buffers: shared hit=26
                                       ->  Seq Scan on order_details od  (cost=0.00..33.55 rows=2155 width=12) (actual time=0.002..0.162 rows=2155 loops=1)
                                             Buffers: shared hit=12
                                       ->  Hash  (cost=22.30..22.30 rows=830 width=8) (actual time=0.233..0.233 rows=830 loops=1)
                                             Buckets: 1024  Batches: 1  Memory Usage: 41kB
                                             Buffers: shared hit=14
                                             ->  Seq Scan on orders o  (cost=0.00..22.30 rows=830 width=8) (actual time=0.004..0.112 rows=830 loops=1)
                                                   Buffers: shared hit=14
                                 ->  Hash  (cost=1.09..1.09 rows=9 width=98) (actual time=0.011..0.011 rows=9 loops=1)
                                       Buckets: 1024  Batches: 1  Memory Usage: 9kB
                                       Buffers: shared hit=1
                                       ->  Seq Scan on employees e  (cost=0.00..1.09 rows=9 width=98) (actual time=0.006..0.007 rows=9 loops=1)
                                             Buffers: shared hit=1
 Planning:
   Buffers: shared hit=15
 Planning Time: 0.330 ms
 Execution Time: 2.692 ms
(38 rows)
)






CREATE INDEX idx_orders_employee_id
ON orders(employee_id);











 ->  WindowAgg  (cost=313.89..356.99 rows=2155 width=146) (actual time=2.421..2.433 rows=3 loops=1)
         Run Condition: (row_number() OVER (?) <= 1)
         Buffers: shared hit=27
         ->  Sort  (cost=313.89..319.28 rows=2155 width=136) (actual time=2.414..2.420 rows=27 loops=1)
               Sort Key: table1.year, table1.chiffre_aff DESC
               Sort Method: quicksort  Memory: 26kB
               Buffers: shared hit=27
               ->  Subquery Scan on table1  (cost=140.70..194.57 rows=2155 width=136) (actual time=2.349..2.364 rows=27 loops=1)
                     Buffers: shared hit=27
                     ->  HashAggregate  (cost=140.70..173.02 rows=2155 width=138) (actual time=2.349..2.362 rows=27 loops=1)
                           Group Key: to_char((o.order_date)::timestamp with time zone, 'YYYY'::text), o.employee_id, e.first_name, e.last_name
                           Batches: 1  Memory Usage: 121kB
                           Buffers: shared hit=27
                           ->  Hash Join  (cost=33.88..92.21 rows=2155 width=140) (actual time=0.488..1.704 rows=2155 loops=1)
                                 Hash Cond: (o.employee_id = e.employee_id)
                                 Buffers: shared hit=27
                                 ->  Hash Join  (cost=32.67..71.92 rows=2155 width=16) (actual time=0.431..0.909 rows=2155 loops=1)
                                       Hash Cond: (od.order_id = o.order_id)
                                       Buffers: shared hit=26
                                       ->  Seq Scan on order_details od  (cost=0.00..33.55 rows=2155 width=12) (actual time=0.003..0.117 rows=2155 loops=1)
                                             Buffers: shared hit=12
                                       ->  Hash  (cost=22.30..22.30 rows=830 width=8) (actual time=0.390..0.391 rows=830 loops=1)
                                             Buckets: 1024  Batches: 1  Memory Usage: 41kB
                                             Buffers: shared hit=14
                                             ->  Seq Scan on orders o  (cost=0.00..22.30 rows=830 width=8) (actual time=0.004..0.110 rows=830 loops=1)
                                                   Buffers: shared hit=14
                                 ->  Hash  (cost=1.09..1.09 rows=9 width=98) (actual time=0.012..0.013 rows=9 loops=1)
                                       Buckets: 1024  Batches: 1  Memory Usage: 9kB
                                       Buffers: shared hit=1
                                       ->  Seq Scan on employees e  (cost=0.00..1.09 rows=9 width=98) (actual time=0.006..0.008 rows=9 loops=1)
                                             Buffers: shared hit=1
 Planning:
   Buffers: shared hit=33 read=1
 Planning Time: 1.066 ms
 Execution Time: 2.543 ms
(38 rows)






VERIFIER INDEX EXISTANTS
SELECT
    indexname,
    indexdef
FROM pg_indexes
WHERE tablename = 'orders';


CREATE INDEX idx_orders_employee_id
ON orders(employee_id);



