-- Customer dimension table with analytics
-- Provides customer-level insights and segmentation

with customer_orders as (
    select 
        customer_key,
        min(order_date) as first_order_date,
        max(order_date) as last_order_date,
        count(*) as total_orders,
        sum(gross_item_sales_amount) as total_sales,
        avg(gross_item_sales_amount) as avg_order_value,
        sum(item_discount_amount) as total_discounts,
        case 
            when count(*) >= 20 then 'High-Value'
            when count(*) >= 10 then 'Mid-Value'
            else 'Low-Value'
        end as customer_segment
    from {{ ref('fact_orders') }}
    group by customer_key
),

customer_ranking as (
    select 
        customer_key,
        first_order_date,
        last_order_date,
        total_orders,
        total_sales,
        avg_order_value,
        total_discounts,
        customer_segment,
        row_number() over (order by total_sales desc) as sales_rank
    from customer_orders
)

select 
    customer_key,
    first_order_date,
    last_order_date,
    total_orders,
    total_sales,
    avg_order_value,
    total_discounts,
    customer_segment,
    sales_rank
from customer_ranking
order by sales_rank
