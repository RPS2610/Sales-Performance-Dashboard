import sqlite3
import pandas as pd
from pathlib import Path

csv_file = Path("data/clean/superstore_clean.csv")
database_file = Path("reports/sales_database.db")

df = pd.read_csv(csv_file)

connection = sqlite3.connect(database_file)

csv_sales = df["Sales"].sum()
csv_profit = df["Profit"].sum()
csv_rows = len(df)

db_sales = connection.execute(
    "SELECT SUM(sales) FROM fact_sales"
).fetchone()[0]

db_profit = connection.execute(
    "SELECT SUM(profit) FROM fact_sales"
).fetchone()[0]

db_rows = connection.execute(
    "SELECT COUNT(*) FROM fact_sales"
).fetchone()[0]

connection.close()


def calculate_difference(source_value, database_value):
    if source_value == 0:
        return 0

    return abs(source_value - database_value) / abs(source_value) * 100


sales_difference = calculate_difference(csv_sales, db_sales)
profit_difference = calculate_difference(csv_profit, db_profit)

print("DATA VALIDATION REPORT")
print("-" * 40)

print(f"CSV Rows: {csv_rows}")
print(f"Database Rows: {db_rows}")

print(f"\nCSV Sales: {csv_sales:.2f}")
print(f"Database Sales: {db_sales:.2f}")
print(f"Sales Difference: {sales_difference:.6f}%")

print(f"\nCSV Profit: {csv_profit:.2f}")
print(f"Database Profit: {db_profit:.2f}")
print(f"Profit Difference: {profit_difference:.6f}%")

if (
    csv_rows == db_rows
    and sales_difference <= 0.1
    and profit_difference <= 0.1
):
    print("\nVALIDATION PASSED")
    print("CSV and database totals match within 0.1%.")
else:
    print("\nVALIDATION FAILED")
    print("Please check the data loading and cleaning process.")