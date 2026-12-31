with source1 as (
    select * from {{ source('northwind', 'products') }}
),
req as (
    select
        product_id,
         product_name,
          category_id,
           unit_price,
            discontinued = 1 as is_discontinued
    from source1
)
select * from req