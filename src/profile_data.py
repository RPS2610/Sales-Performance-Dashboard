import pandas as pd

file_path = "data/raw/Sample - Superstore.csv"

df = pd.read_csv(file_path, encoding="latin1")

print("========== DATA QUALITY PROFILE ==========")

print("\n1. DATE ANALYSIS")

order_dates = pd.to_datetime(df["Order Date"], errors="coerce")
ship_dates = pd.to_datetime(df["Ship Date"], errors="coerce")

print("Invalid Order Dates:", order_dates.isna().sum())
print("Invalid Ship Dates:", ship_dates.isna().sum())

print("Orders with Ship Date before Order Date:",
      (ship_dates < order_dates).sum())


print("\n2. SALES ANALYSIS")

print("Negative Sales:", (df["Sales"] < 0).sum())
print("Zero Sales:", (df["Sales"] == 0).sum())

print("Minimum Sales:", df["Sales"].min())
print("Maximum Sales:", df["Sales"].max())


print("\n3. QUANTITY ANALYSIS")

print("Zero or Negative Quantity:",
      (df["Quantity"] <= 0).sum())

print("Minimum Quantity:", df["Quantity"].min())
print("Maximum Quantity:", df["Quantity"].max())


print("\n4. DISCOUNT ANALYSIS")

print("Discount below 0:",
      (df["Discount"] < 0).sum())

print("Discount above 1:",
      (df["Discount"] > 1).sum())

print("Minimum Discount:", df["Discount"].min())
print("Maximum Discount:", df["Discount"].max())


print("\n5. PROFIT ANALYSIS")

print("Negative Profit:", (df["Profit"] < 0).sum())
print("Zero Profit:", (df["Profit"] == 0).sum())

print("Minimum Profit:", df["Profit"].min())
print("Maximum Profit:", df["Profit"].max())


print("\n6. CATEGORY ANALYSIS")

print(df["Category"].value_counts())

print("\nSub-Categories:")
print(df["Sub-Category"].value_counts())


print("\n7. REGION ANALYSIS")

print(df["Region"].value_counts())


print("\n8. UNIQUE VALUES")

print("Unique Orders:", df["Order ID"].nunique())
print("Unique Customers:", df["Customer ID"].nunique())
print("Unique Products:", df["Product ID"].nunique())


print("\n9. TOTAL SALES AND PROFIT")

print("Total Sales:", round(df["Sales"].sum(), 2))
print("Total Profit:", round(df["Profit"].sum(), 2))

print("\n========== ANALYSIS COMPLETED ==========")