import pandas as pd
from pathlib import Path

input_file = Path("data/raw/Sample - Superstore.csv")
output_file = Path("data/clean/superstore_clean.csv")
log_file = Path("reports/data_quality_log.csv")

df = pd.read_csv(input_file, encoding="latin1")

original_rows = len(df)

quality_log = []


def log_issue(issue, rule_applied, rows_affected):
    quality_log.append({
        "issue": issue,
        "rule_applied": rule_applied,
        "rows_affected": int(rows_affected)
    })


print("Starting Data Cleaning...")
print("Original Rows:", original_rows)


# 1. Remove duplicate records

duplicate_count = df.duplicated().sum()

df = df.drop_duplicates()

log_issue(
    "Duplicate rows",
    "Remove completely duplicated records",
    duplicate_count
)


# 2. Handle missing values

missing_count = df.isnull().any(axis=1).sum()

log_issue(
    "Missing values",
    "Identify rows containing missing values; do not silently delete them",
    missing_count
)


# 3. Convert Order Date

invalid_order_dates = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
).isna().sum()

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

log_issue(
    "Order Date format",
    "Convert Order Date into datetime format",
    invalid_order_dates
)


# 4. Convert Ship Date

invalid_ship_dates = pd.to_datetime(
    df["Ship Date"],
    errors="coerce"
).isna().sum()

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    errors="coerce"
)

log_issue(
    "Ship Date format",
    "Convert Ship Date into datetime format",
    invalid_ship_dates
)


# 5. Remove extra spaces from text columns

text_columns = df.select_dtypes(include=["object"]).columns

text_rows_affected = 0

for column in text_columns:
    original_values = df[column].copy()

    df[column] = df[column].astype("string").str.strip()

    changed = original_values.ne(df[column]).fillna(False)

    text_rows_affected += changed.sum()

log_issue(
    "Extra spaces in text",
    "Remove leading and trailing spaces from text columns",
    text_rows_affected
)


# 6. Convert Postal Code to text

df["Postal Code"] = df["Postal Code"].astype("string")

log_issue(
    "Postal Code data type",
    "Convert Postal Code from numeric to text",
    len(df)
)


# 7. Check negative sales

negative_sales = (df["Sales"] < 0).sum()

log_issue(
    "Negative sales",
    "Identify negative sales values without deleting records",
    negative_sales
)


# 8. Check invalid quantities

invalid_quantity = (df["Quantity"] <= 0).sum()

log_issue(
    "Invalid quantity",
    "Identify zero or negative quantities",
    invalid_quantity
)


# 9. Check invalid discounts

invalid_discount = (
    (df["Discount"] < 0) |
    (df["Discount"] > 1)
).sum()

log_issue(
    "Invalid discount",
    "Identify discounts outside the range 0 to 1",
    invalid_discount
)


# 10. Check incorrect shipping dates

invalid_shipping_sequence = (
    df["Ship Date"] < df["Order Date"]
).sum()

log_issue(
    "Invalid shipping sequence",
    "Identify shipping dates earlier than order dates",
    invalid_shipping_sequence
)


# Save cleaned dataset

output_file.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_file, index=False)


# Save data quality log

log_file.parent.mkdir(parents=True, exist_ok=True)

quality_log_df = pd.DataFrame(
    quality_log,
    columns=["issue", "rule_applied", "rows_affected"]
)

quality_log_df.to_csv(log_file, index=False)


print("\nCleaning Completed!")

print("Original Rows:", original_rows)
print("Cleaned Rows:", len(df))

print("Cleaned File:", output_file)
print("Quality Log:", log_file)

print("\nData Quality Log:")
print(quality_log_df)