import sqlite3
import pandas as pd
from pathlib import Path

database_file = Path("reports/sales_database.db")
output_folder = Path("reports/analysis_results")

output_folder.mkdir(parents=True, exist_ok=True)

connection = sqlite3.connect(database_file)

queries = {
    "kpi_summary": """
        SELECT
            ROUND(SUM(sales), 2) AS total_sales,
            ROUND(SUM(profit), 2) AS total_profit,
            COUNT(DISTINCT order_id) AS total_orders,
            COUNT(DISTINCT customer_key) AS total_customers,
            SUM(quantity) AS total_quantity,
            ROUND(AVG(discount), 2) AS average_discount
        FROM fact_sales
    """,

    "top_10_products": """
        SELECT
            p.product_name,
            p.category,
            ROUND(SUM(f.sales), 2) AS total_sales
        FROM fact_sales f
        JOIN dim_product p
            ON f.product_key = p.product_key
        GROUP BY p.product_name, p.category
        ORDER BY total_sales DESC
        LIMIT 10
    """,

    "monthly_sales": """
        SELECT
            d.year,
            d.month,
            d.month_name,
            ROUND(SUM(f.sales), 2) AS monthly_sales,
            ROUND(SUM(f.profit), 2) AS monthly_profit
        FROM fact_sales f
        JOIN dim_date d
            ON f.order_date_key = d.date_key
        GROUP BY d.year, d.month, d.month_name
        ORDER BY d.year, d.month
    """,

    "regional_sales": """
        SELECT
            l.region,
            ROUND(SUM(f.sales), 2) AS total_sales,
            ROUND(SUM(f.profit), 2) AS total_profit
        FROM fact_sales f
        JOIN dim_location l
            ON f.location_key = l.location_key
        GROUP BY l.region
        ORDER BY total_sales DESC
    """,

    "category_sales": """
        SELECT
            p.category,
            ROUND(SUM(f.sales), 2) AS total_sales,
            ROUND(SUM(f.profit), 2) AS total_profit
        FROM fact_sales f
        JOIN dim_product p
            ON f.product_key = p.product_key
        GROUP BY p.category
        ORDER BY total_sales DESC
    """,

    "segment_sales": """
        SELECT
            c.segment,
            ROUND(SUM(f.sales), 2) AS total_sales,
            ROUND(SUM(f.profit), 2) AS total_profit,
            COUNT(DISTINCT f.order_id) AS total_orders
        FROM fact_sales f
        JOIN dim_customer c
            ON f.customer_key = c.customer_key
        GROUP BY c.segment
        ORDER BY total_sales DESC
    """,

    "top_10_states": """
        SELECT
            l.state,
            l.region,
            ROUND(SUM(f.sales), 2) AS total_sales,
            ROUND(SUM(f.profit), 2) AS total_profit
        FROM fact_sales f
        JOIN dim_location l
            ON f.location_key = l.location_key
        GROUP BY l.state, l.region
        ORDER BY total_sales DESC
        LIMIT 10
    """,

    "subcategory_sales": """
        SELECT
            p.category,
            p.sub_category,
            ROUND(SUM(f.sales), 2) AS total_sales,
            ROUND(SUM(f.profit), 2) AS total_profit
        FROM fact_sales f
        JOIN dim_product p
            ON f.product_key = p.product_key
        GROUP BY p.category, p.sub_category
        ORDER BY total_sales DESC
    """
}

print("Running SQL Analysis...\n")

for name, query in queries.items():
    result = pd.read_sql_query(query, connection)

    output_file = output_folder / f"{name}.csv"
    result.to_csv(output_file, index=False)

    print(f"Exported: {output_file}")

    if name == "kpi_summary":
        print("\nKPI Summary:")
        print(result.to_string(index=False))

connection.close()

print("\nSQL Analysis Completed Successfully!")