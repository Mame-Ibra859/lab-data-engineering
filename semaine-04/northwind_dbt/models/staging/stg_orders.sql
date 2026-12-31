with source as (
    select * from {{ source('northwind', 'orders') }}
),
renamed as (
    select
        order_id,
        customer_id,
        employee_id,
        order_date,
        required_date,
        shipped_date,
        ship_via as shipper_id,
        freight,
        ship_country,
        order_date is null as is_order_date_missing
    from source
)
select * from renamed