import sqlite3
import pandas as pd
from pathlib import Path

csv_file = Path("data/clean/superstore_clean.csv")
schema_file = Path("sql/schema.sql")
database_file = Path("reports/sales_database.db")

df = pd.read_csv(csv_file)

database_file.parent.mkdir(parents=True, exist_ok=True)

connection = sqlite3.connect(database_file)
connection.execute("PRAGMA foreign_keys = ON")

with open(schema_file, "r", encoding="utf-8") as file:
    schema = file.read()

connection.executescript(schema)

print("Loading Dimension Tables...")


# Customer Dimension

customers = df[
    ["Customer ID", "Customer Name", "Segment"]
].copy()

customers["Customer ID"] = (
    customers["Customer ID"].astype("string").str.strip()
)

customers = customers.drop_duplicates(
    subset=["Customer ID"],
    keep="first"
)

customers = customers.rename(columns={
    "Customer ID": "customer_id",
    "Customer Name": "customer_name",
    "Segment": "segment"
})

customers.to_sql(
    "dim_customer",
    connection,
    if_exists="append",
    index=False
)

print("Customers loaded:", len(customers))


# Product Dimension

products = df[
    ["Product ID", "Product Name", "Category", "Sub-Category"]
].copy()

products["Product ID"] = (
    products["Product ID"].astype("string").str.strip()
)

products = products.dropna(subset=["Product ID"])

products = products.drop_duplicates(
    subset=["Product ID"],
    keep="first"
)

products = products.rename(columns={
    "Product ID": "product_id",
    "Product Name": "product_name",
    "Category": "category",
    "Sub-Category": "sub_category"
})

products.to_sql(
    "dim_product",
    connection,
    if_exists="append",
    index=False
)

print("Products loaded:", len(products))


# Location Dimension

location_columns = [
    "Country",
    "City",
    "State",
    "Postal Code",
    "Region"
]

locations = df[location_columns].copy()

for column in location_columns:
    locations[column] = (
        locations[column].astype("string").str.strip()
    )

locations = locations.drop_duplicates()

locations = locations.rename(columns={
    "Country": "country",
    "City": "city",
    "State": "state",
    "Postal Code": "postal_code",
    "Region": "region"
})

locations.to_sql(
    "dim_location",
    connection,
    if_exists="append",
    index=False
)

print("Locations loaded:", len(locations))


# Shipping Mode Dimension

ship_modes = df[["Ship Mode"]].copy()

ship_modes["Ship Mode"] = (
    ship_modes["Ship Mode"].astype("string").str.strip()
)

ship_modes = ship_modes.drop_duplicates()

ship_modes = ship_modes.rename(columns={
    "Ship Mode": "ship_mode"
})

ship_modes.to_sql(
    "dim_ship_mode",
    connection,
    if_exists="append",
    index=False
)

print("Shipping modes loaded:", len(ship_modes))


# Date Dimension

order_dates = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

ship_dates = pd.to_datetime(
    df["Ship Date"],
    errors="coerce"
)

all_dates = pd.concat(
    [order_dates, ship_dates],
    ignore_index=True
).dropna().drop_duplicates().sort_values()

date_dimension = pd.DataFrame({
    "full_date": all_dates.dt.strftime("%Y-%m-%d"),
    "year": all_dates.dt.year,
    "month": all_dates.dt.month,
    "month_name": all_dates.dt.month_name(),
    "quarter": all_dates.dt.quarter,
    "day": all_dates.dt.day
})

date_dimension["date_key"] = pd.to_datetime(
    date_dimension["full_date"]
).dt.strftime("%Y%m%d").astype(int)

date_dimension = date_dimension[
    [
        "date_key",
        "full_date",
        "year",
        "month",
        "month_name",
        "quarter",
        "day"
    ]
]

date_dimension.to_sql(
    "dim_date",
    connection,
    if_exists="append",
    index=False
)

print("Dates loaded:", len(date_dimension))


print("\nLoading Fact Table...")


# Create Lookup Dictionaries

customer_lookup = pd.read_sql(
    "SELECT customer_id, customer_key FROM dim_customer",
    connection
)

customer_lookup["customer_id"] = (
    customer_lookup["customer_id"].astype("string").str.strip()
)

customer_lookup = customer_lookup.set_index(
    "customer_id"
)["customer_key"].to_dict()


product_lookup = pd.read_sql(
    "SELECT product_id, product_key FROM dim_product",
    connection
)

product_lookup["product_id"] = (
    product_lookup["product_id"].astype("string").str.strip()
)

product_lookup = product_lookup.set_index(
    "product_id"
)["product_key"].to_dict()


location_lookup = pd.read_sql(
    """
    SELECT country, city, state, postal_code, region, location_key
    FROM dim_location
    """,
    connection
)

location_columns_db = [
    "country",
    "city",
    "state",
    "postal_code",
    "region"
]

for column in location_columns_db:
    location_lookup[column] = (
        location_lookup[column].astype("string").str.strip()
    )

location_lookup = location_lookup.set_index(
    location_columns_db
)["location_key"].to_dict()


ship_lookup = pd.read_sql(
    "SELECT ship_mode, ship_mode_key FROM dim_ship_mode",
    connection
)

ship_lookup["ship_mode"] = (
    ship_lookup["ship_mode"].astype("string").str.strip()
)

ship_lookup = ship_lookup.set_index(
    "ship_mode"
)["ship_mode_key"].to_dict()


date_lookup = pd.read_sql(
    "SELECT full_date, date_key FROM dim_date",
    connection
)

date_lookup = date_lookup.set_index(
    "full_date"
)["date_key"].to_dict()


# Prepare Fact Table

fact = df.copy()

fact["Customer ID"] = (
    fact["Customer ID"].astype("string").str.strip()
)

fact["Product ID"] = (
    fact["Product ID"].astype("string").str.strip()
)

fact["Ship Mode"] = (
    fact["Ship Mode"].astype("string").str.strip()
)

fact["customer_key"] = fact["Customer ID"].map(
    customer_lookup
)

fact["product_key"] = fact["Product ID"].map(
    product_lookup
)

fact["postal_code"] = (
    fact["Postal Code"].astype("string").str.strip()
)

fact["location_key"] = fact.apply(
    lambda row: location_lookup[
        (
            str(row["Country"]).strip(),
            str(row["City"]).strip(),
            str(row["State"]).strip(),
            str(row["postal_code"]).strip(),
            str(row["Region"]).strip()
        )
    ],
    axis=1
)

fact["ship_mode_key"] = fact["Ship Mode"].map(
    ship_lookup
)

fact["order_date"] = pd.to_datetime(
    fact["Order Date"]
).dt.strftime("%Y-%m-%d")

fact["ship_date"] = pd.to_datetime(
    fact["Ship Date"]
).dt.strftime("%Y-%m-%d")

fact["order_date_key"] = fact["order_date"].map(
    date_lookup
)

fact["ship_date_key"] = fact["ship_date"].map(
    date_lookup
)


# Build Fact Sales Table

fact_table = fact[
    [
        "Row ID",
        "Order ID",
        "customer_key",
        "product_key",
        "location_key",
        "order_date_key",
        "ship_date_key",
        "ship_mode_key",
        "Sales",
        "Quantity",
        "Discount",
        "Profit"
    ]
].copy()

fact_table.columns = [
    "row_id",
    "order_id",
    "customer_key",
    "product_key",
    "location_key",
    "order_date_key",
    "ship_date_key",
    "ship_mode_key",
    "sales",
    "quantity",
    "discount",
    "profit"
]

fact_table.to_sql(
    "fact_sales",
    connection,
    if_exists="append",
    index=False
)


print("\nDatabase Loading Completed!")


# Verify Table Counts

tables = [
    "dim_customer",
    "dim_product",
    "dim_location",
    "dim_date",
    "dim_ship_mode",
    "fact_sales"
]

for table in tables:
    count = connection.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table}: {count} rows")


# Verify Total Sales and Profit

total_sales = connection.execute(
    "SELECT ROUND(SUM(sales), 2) FROM fact_sales"
).fetchone()[0]

total_profit = connection.execute(
    "SELECT ROUND(SUM(profit), 2) FROM fact_sales"
).fetchone()[0]

print("\nTotal Sales:", total_sales)
print("Total Profit:", total_profit)

connection.close()