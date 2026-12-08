import pandas as pd
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Sales Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

data_file = Path("data/clean/superstore_clean.csv")


@st.cache_data
def load_data():
    data = pd.read_csv(data_file)

    data["Order Date"] = pd.to_datetime(data["Order Date"])
    data["Ship Date"] = pd.to_datetime(data["Ship Date"])

    return data


df = load_data()

st.title("Sales Performance Dashboard")
st.write("Interactive analysis of retail sales performance.")

st.sidebar.header("Dashboard Filters")

regions = sorted(df["Region"].dropna().unique())
categories = sorted(df["Category"].dropna().unique())
segments = sorted(df["Segment"].dropna().unique())

selected_regions = st.sidebar.multiselect(
    "Select Region",
    regions,
    default=regions
)

selected_categories = st.sidebar.multiselect(
    "Select Category",
    categories,
    default=categories
)

selected_segments = st.sidebar.multiselect(
    "Select Customer Segment",
    segments,
    default=segments
)

filtered_df = df[
    df["Region"].isin(selected_regions)
    & df["Category"].isin(selected_categories)
    & df["Segment"].isin(selected_segments)
].copy()


# KPI Section

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()
total_quantity = filtered_df["Quantity"].sum()

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Total Customers", f"{total_customers:,}")
col5.metric("Quantity Sold", f"{total_quantity:,}")


# Monthly Sales Trend

st.subheader("Monthly Sales Trend")

filtered_df["Month"] = (
    filtered_df["Order Date"].dt.to_period("M").astype(str)
)

monthly_sales = (
    filtered_df.groupby("Month")["Sales"]
    .sum()
    .reset_index()
)

monthly_sales = monthly_sales.sort_values("Month")

st.line_chart(
    monthly_sales.set_index("Month")["Sales"]
)


# Regional Sales

st.subheader("Sales by Region")

regional_sales = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(regional_sales)


# Category Sales

st.subheader("Sales by Category")

category_sales = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(category_sales)


# Top 10 Products

st.subheader("Top 10 Products by Sales")

top_products = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_products)


# Sales and Profit by Region

st.subheader("Regional Sales and Profit")

regional_performance = (
    filtered_df.groupby("Region")[["Sales", "Profit"]]
    .sum()
    .round(2)
)

st.dataframe(
    regional_performance,
    use_container_width=True
)


# Data Preview

with st.expander("View Filtered Data"):
    st.dataframe(
        filtered_df,
        use_container_width=True
    )

st.caption("Sales Performance Dashboard | Retail Sales Analysis")