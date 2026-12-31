with source1 as (
    select * from {{ source('northwind', 'customers') }}
),
req as (
    select
        customer_id,
        company_name as customer_name,
        city,
        country
    from source1
)
select * from req