with source1 as (
    select * from {{ source('northwind', 'order_details') }}
),
req as (
    select
      order_id, product_id, unit_price, quantity, discount
    from source1
)
select * from req