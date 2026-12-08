import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

input_folder = Path("reports/analysis_results")
output_folder = Path("reports/figures")

output_folder.mkdir(parents=True, exist_ok=True)


# 1. Monthly Sales Trend

monthly = pd.read_csv(input_folder / "monthly_sales.csv")

monthly["month_year"] = (
    monthly["month_name"] + " " + monthly["year"].astype(str)
)

plt.figure(figsize=(12, 6))

plt.plot(
    monthly["month_year"],
    monthly["monthly_sales"],
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig(output_folder / "monthly_sales_trend.png", dpi=300)
plt.close()


# 2. Regional Sales

regional = pd.read_csv(input_folder / "regional_sales.csv")

plt.figure(figsize=(8, 6))

plt.bar(
    regional["region"],
    regional["total_sales"]
)

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(output_folder / "regional_sales.png", dpi=300)
plt.close()


# 3. Category Sales

category = pd.read_csv(input_folder / "category_sales.csv")

plt.figure(figsize=(8, 6))

plt.bar(
    category["category"],
    category["total_sales"]
)

plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(output_folder / "category_sales.png", dpi=300)
plt.close()


# 4. Top 10 Products

products = pd.read_csv(input_folder / "top_10_products.csv")

products = products.sort_values(
    "total_sales",
    ascending=True
)

plt.figure(figsize=(12, 7))

plt.barh(
    products["product_name"],
    products["total_sales"]
)

plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product")

plt.tight_layout()

plt.savefig(output_folder / "top_10_products.png", dpi=300)
plt.close()


print("All charts created successfully!")

print("Charts saved in:", output_folder)