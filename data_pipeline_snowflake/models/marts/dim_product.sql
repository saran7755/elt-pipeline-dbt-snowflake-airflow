-- Product dimension table for product analytics
-- Provides product-level insights and performance metrics

with product_performance as (
    select 
        li.part_key as product_key,
        count(*) as order_frequency,
        sum(li.quantity) as total_quantity_sold,
        avg(li.extended_price) as avg_price_per_unit,
        sum(li.extended_price) as total_revenue,
        sum(li.discount_percentage * li.extended_price) as total_discount_given,
        case 
            when sum(li.quantity) >= 100 then 'High-Volume'
            when sum(li.quantity) >= 50 then 'Medium-Volume'
            else 'Low-Volume'
        end as volume_category
    from {{ ref('stg_tpch_line_items') }} li
    group by li.part_key
),

product_ranking as (
    select 
        product_key,
        order_frequency,
        total_quantity_sold,
        avg_price_per_unit,
        total_revenue,
        total_discount_given,
        volume_category,
        row_number() over (order by total_revenue desc) as revenue_rank
    from product_performance
)

select 
    product_key,
    order_frequency,
    total_quantity_sold,
    avg_price_per_unit,
    total_revenue,
    total_discount_given,
    volume_category,
    revenue_rank
from product_ranking
order by revenue_rank
