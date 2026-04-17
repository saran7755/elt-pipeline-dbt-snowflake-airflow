# ELT Pipeline with dbt, Snowflake, and Airflow

A complete production-grade ELT (Extract, Load, Transform) pipeline that demonstrates modern data engineering practices using industry-standard tools.

## 🚀 Project Overview

**Built by Sara Flakes** - This project transforms raw e-commerce data from Snowflake's TPC-H benchmark dataset into clean, analytics-ready business insights. The pipeline processes **1.5 million orders** with **$229 billion** in sales volume, demonstrating real-world data engineering capabilities and hands-on expertise in modern data engineering practices.

## 🏗️ Architecture

```
Raw Data (Snowflake Sample Data)
    ↓
Staging Layer (Clean & Rename)
    ↓  
Intermediate Layer (Business Logic)
    ↓
Final Analytics Layer (Business Ready)
    ↓
Airflow Orchestration (Automation)
```

## 🛠️ Technology Stack

- **Snowflake** - Cloud data warehouse for storage and compute
- **dbt** - Data transformation tool for SQL engineering
- **Airflow** - Workflow orchestration for automation
- **Python** - Additional scripting and automation

## 📊 Pipeline Results

### Business Metrics Generated
- **Total Orders Processed:** 1,500,000
- **Total Sales Volume:** $229,577,310,901
- **Total Discounts:** $11,475,088,013
- **Average Order Value:** $153,052
- **Data Quality Score:** 100% (9/9 tests passed)

### Data Layers Created
1. **Staging Layer**
   - `stg_tpch_orders` - Cleaned orders data
   - `stg_tpch_line_items` - Cleaned line items with unique IDs

2. **Intermediate Layer**
   - `int_order_items` - Orders + items joined with discount calculations
   - `int_order_items_summary` - Aggregated order metrics

3. **Final Analytics Layer**
   - `fact_orders` - Business-ready analytics table

## 🧪 Data Quality Tests

The pipeline includes comprehensive data validation:
- ✅ No null order keys
- ✅ All order keys are unique
- ✅ Valid order status codes (P, O, F)
- ✅ Valid date ranges
- ✅ Proper table relationships
- ✅ Discount calculations validated

## 🚀 Quick Start

### Prerequisites
- Snowflake account with admin privileges
- dbt Core installed (`pip install dbt-core dbt-snowflake`)
- Python 3.8+
- Git (for package management)

### Setup Instructions

1. **Snowflake Setup**
   ```sql
   use role accountadmin;
   create warehouse if not exists dbt_wh with warehouse_size='x-small';
   create database if not exists dbt_db;
   create role if not exists dbt_role;
   grant usage on warehouse dbt_wh to role dbt_role;
   grant all on database dbt_db to role dbt_role;
   grant role dbt_role to user <YOUR_USER>;
   use role dbt_role;
   create schema if not exists dbt_db.dbt_schema;
   ```

2. **dbt Configuration**
   ```yaml
   # ~/.dbt/profiles.yml
   data_pipeline_snowflake:
     target: dev
     outputs:
       dev:
         type: snowflake
         account: <your_account>
         user: <your_user>
         password: <your_password>
         role: dbt_role
         database: dbt_db
         warehouse: dbt_wh
         schema: dbt_schema
         threads: 4
   ```

3. **Run Pipeline**
   ```bash
   cd data_pipeline_snowflake
   dbt deps    # Install dependencies
   dbt run     # Execute transformations
   dbt test    # Run data quality tests
   ```

## 📁 Project Structure

```
├── data_pipeline_snowflake/          # dbt project
│   ├── models/
│   │   ├── staging/              # Raw data cleaning
│   │   ├── marts/               # Business analytics
│   ├── macros/                 # Reusable SQL functions
│   ├── tests/                  # Data quality tests
│   └── dbt_project.yml         # dbt configuration
├── dbt_dag/                    # Airflow orchestration
│   ├── dags/
│   │   └── dbt_dag.py        # Airflow DAG
│   ├── requirements.txt
│   └── Dockerfile
└── README.md                     # This file
```

## 🎯 Business Value & Insights

### Sample Business Questions Answered
```sql
-- What are our total sales?
SELECT SUM(gross_item_sales_amount) FROM fact_orders;

-- Who are our best customers?
SELECT customer_key, SUM(gross_item_sales_amount) as total_sales
FROM fact_orders GROUP BY customer_key ORDER BY total_sales DESC LIMIT 10;

-- What's our order fulfillment rate?
SELECT status_code, COUNT(*) as orders FROM fact_orders GROUP BY status_code;
```

### Key Findings
- **Top Customer:** Customer 143500 with $7.1M in sales
- **Order Status:** 48.8% open, 48.6% fulfilled, 2.6% pending
- **High-Value Orders:** Average $153K per order

## 🔧 Development Features

- **Modular Architecture:** Clear separation of staging, intermediate, and marts layers
- **Data Quality:** Comprehensive testing with custom validation
- **Reusability:** Macros for common calculations (discount logic)
- **Documentation:** Auto-generated documentation with dbt docs
- **Orchestration:** Airflow DAG for production deployment

## 📈 Performance

- **Processing Time:** ~17 seconds for 1.5M orders
- **Data Volume:** 6M+ source rows → 1.5M analytics rows
- **Concurrency:** 4-thread parallel processing
- **Warehouse Usage:** X-Small Snowflake warehouse

## 🎓 Learning Outcomes

This project demonstrates proficiency in:
- **Modern Data Engineering:** ELT patterns and best practices
- **SQL Engineering:** Complex transformations and joins
- **Data Quality:** Testing and validation frameworks
- **Cloud Platforms:** Snowflake warehouse management
- **Data Tools:** dbt for transformation, Airflow for orchestration
- **Production Thinking:** Security, permissions, and scalability

## 🌟 Portfolio Highlights

Perfect for demonstrating to employers because it shows:
- ✅ **Real data volumes** (1.5M+ records)
- ✅ **Business impact** ($229B in analyzed sales)
- ✅ **Production-ready code** (tests, documentation, orchestration)
- ✅ **Modern stack** (what companies actually use)
- ✅ **End-to-end ownership** (raw data → business insights)

## 🤝 Contributing

This is a learning project. Feel free to:
- Explore the data models
- Run the pipeline locally
- Modify transformations for new insights
- Add additional tests and validations

## 📄 License

MIT License - feel free to use for learning and portfolio projects.

---

**Built with ❤️ for data engineering learning and portfolio development**
```

## Successful deployment in Airflow
![img_1.png](img_1.png)
