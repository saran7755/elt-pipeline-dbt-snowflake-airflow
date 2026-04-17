import snowflake.connector
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime

# Connection parameters
conn_params = {
    'user': 'SARAFLAKES',
    'password': '5araFlake50000',
    'account': 'pl56807.me-central2.gcp',
    'role': 'dbt_role',
    'warehouse': 'dbt_wh',
    'database': 'dbt_db',
    'schema': 'dbt_schema'
}

def create_visualizations():
    """Create data visualizations from ELT pipeline results"""
    
    try:
        conn = snowflake.connector.connect(**conn_params)
        cursor = conn.cursor()
        
        print("🎨 Creating Data Visualizations from ELT Pipeline Results")
        print("=" * 60)
        
        # 1. Customer Segmentation Analysis
        print("\n1. CUSTOMER SEGMENTATION ANALYSIS")
        cursor.execute("""
            SELECT customer_segment, COUNT(*) as customers, SUM(total_sales) as total_sales
            FROM dim_customer 
            GROUP BY customer_segment
            ORDER BY total_sales DESC
        """)
        
        segments = cursor.fetchall()
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        segment_names = [row[0] for row in segments]
        customer_counts = [row[1] for row in segments]
        sales_values = [row[2] for row in segments]
        
        # Customer segments pie chart
        ax1.pie(customer_counts, labels=segment_names, autopct='%1.1f%%')
        ax1.set_title('Customer Distribution by Segment')
        
        # Sales by segment bar chart
        ax2.bar(segment_names, sales_values, color=['#ff9999','#66b3ff','#99ff99'])
        ax2.set_title('Total Sales by Customer Segment')
        ax2.set_ylabel('Sales ($)')
        plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45)
        
        plt.tight_layout()
        plt.savefig('d:/daproject/customer_segmentation.png', dpi=150, bbox_inches='tight')
        print("✅ Saved: customer_segmentation.png")
        
        # 2. Product Performance Analysis
        print("\n2. PRODUCT PERFORMANCE ANALYSIS")
        cursor.execute("""
            SELECT volume_category, COUNT(*) as products, SUM(total_revenue) as total_revenue
            FROM dim_product 
            GROUP BY volume_category
            ORDER BY total_revenue DESC
        """)
        
        products = cursor.fetchall()
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        volume_cats = [row[0] for row in products]
        product_counts = [row[1] for row in products]
        revenues = [row[2] for row in products]
        
        # Product categories pie chart
        ax1.pie(product_counts, labels=volume_cats, autopct='%1.1f%%')
        ax1.set_title('Product Distribution by Volume Category')
        
        # Revenue by category bar chart
        ax2.bar(volume_cats, revenues, color=['#ff6b6b','#ffd93d','#6bcf7f'])
        ax2.set_title('Total Revenue by Product Volume Category')
        ax2.set_ylabel('Revenue ($)')
        plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45)
        
        plt.tight_layout()
        plt.savefig('d:/daproject/product_performance.png', dpi=150, bbox_inches='tight')
        print("✅ Saved: product_performance.png")
        
        # 3. Sales Trends Analysis
        print("\n3. SALES TRENDS ANALYSIS")
        cursor.execute("""
            SELECT 
                DATE_TRUNC('month', order_date) as month,
                COUNT(*) as orders,
                SUM(gross_item_sales_amount) as sales
            FROM fact_orders 
            WHERE order_date >= '1992-01-01' 
            GROUP BY month
            ORDER BY month
            LIMIT 12
        """)
        
        trends = cursor.fetchall()
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
        
        months = [row[0].strftime('%b %Y') for row in trends]
        order_counts = [row[1] for row in trends]
        sales_amounts = [row[2] / 1000000 for row in trends]  # Convert to millions
        
        # Order count trend
        ax1.plot(range(len(months)), order_counts, marker='o', linewidth=2, color='#1f77b4')
        ax1.set_title('Monthly Order Count Trend')
        ax1.set_ylabel('Number of Orders')
        ax1.set_xticks(range(0, len(months), months, rotation=45)
        ax1.grid(True, alpha=0.3)
        
        # Sales amount trend
        ax2.plot(range(len(months)), sales_amounts, marker='s', linewidth=2, color='#2ca02c')
        ax2.set_title('Monthly Sales Trend (Millions $)')
        ax2.set_ylabel('Sales (Millions $)')
        ax2.set_xticks(range(0, len(months)), months, rotation=45)
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('d:/daproject/sales_trends.png', dpi=150, bbox_inches='tight')
        print("✅ Saved: sales_trends.png")
        
        # 4. Top Customers Analysis
        print("\n4. TOP CUSTOMERS ANALYSIS")
        cursor.execute("""
            SELECT customer_key, total_orders, total_sales, customer_segment
            FROM dim_customer 
            ORDER BY total_sales DESC
            LIMIT 10
        """)
        
        top_customers = cursor.fetchall()
        
        fig, ax = plt.subplots(figsize=(12, 8))
        
        customer_ids = [f"Cust {row[0]}" for row in top_customers]
        sales = [row[1] / 1000000 for row in top_customers]  # Convert to millions
        segments = [row[2] for row in top_customers]
        
        colors = ['#ff9999' if seg == 'Low-Value' else '#66b3ff' if seg == 'Mid-Value' else '#99ff99' for seg in segments]
        
        bars = ax.bar(customer_ids, sales, color=colors)
        ax.set_title('Top 10 Customers by Sales')
        ax.set_ylabel('Sales (Millions $)')
        plt.setp(ax.xaxis.get_majorticklabels(), rotation=45)
        
        # Add customer segment labels
        for i, (bar, seg) in enumerate(zip(bars, segments)):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2, height + height*0.01, seg,
                    ha='center', va='bottom', fontsize=8)
        
        plt.tight_layout()
        plt.savefig('d:/daproject/top_customers.png', dpi=150, bbox_inches='tight')
        print("✅ Saved: top_customers.png")
        
        # 5. Order Status Analysis
        print("\n5. ORDER STATUS ANALYSIS")
        cursor.execute("""
            SELECT status_code, COUNT(*) as orders, SUM(gross_item_sales_amount) as sales
            FROM fact_orders 
            GROUP BY status_code
            ORDER BY orders DESC
        """)
        
        status_data = cursor.fetchall()
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        statuses = [row[0] for row in status_data]
        status_orders = [row[1] for row in status_data]
        status_sales = [row[2] / 1000000 for row in status_data]  # Convert to millions
        
        # Order count by status
        ax1.bar(statuses, status_orders, color=['#ff6b6b', '#2ca02c', '#ffd93d'])
        ax1.set_title('Order Count by Status')
        ax1.set_ylabel('Number of Orders')
        
        # Sales by status
        ax2.bar(statuses, status_sales, color=['#ff6b6b', '#2ca02c', '#ffd93d'])
        ax2.set_title('Sales by Order Status')
        ax2.set_ylabel('Sales (Millions $)')
        
        plt.tight_layout()
        plt.savefig('d:/daproject/order_status.png', dpi=150, bbox_inches='tight')
        print("✅ Saved: order_status.png")
        
        print("\n" + "=" * 60)
        print("🎯 ALL VISUALIZATIONS CREATED SUCCESSFULLY!")
        print("📁 Files saved in: d:/daproject/")
        print("📊 Visualizations created:")
        print("   - customer_segmentation.png")
        print("   - product_performance.png") 
        print("   - sales_trends.png")
        print("   - top_customers.png")
        print("   - order_status.png")
        print("\n💡 These can be added to your GitHub repository and portfolio!")
        
    except Exception as e:
        print(f"❌ Error creating visualizations: {e}")
    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            conn.close()

if __name__ == "__main__":
    create_visualizations()
