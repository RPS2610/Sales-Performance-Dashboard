# Sales Performance Dashboard

## Project Overview

The Sales Performance Dashboard analyzes the Sample - Superstore retail
dataset to help explore sales, profit, product performance, customer
segments, and regional trends. The project uses Python for data
preparation and analysis, SQLite for relational storage and SQL queries,
Streamlit for an interactive dashboard, and Power BI for business
intelligence reporting.

## Problem Statement

Retail and e-commerce businesses generate large amounts of sales data,
making it difficult to identify sales trends, top-performing products,
and regional performance efficiently. This project converts raw retail
sales records into meaningful business insights.

## Objectives

-   Inspect, clean, and validate the source dataset.
-   Organize sales transactions in a relational star-schema database.
-   Use SQL queries to analyze business performance.
-   Calculate key performance indicators (KPIs).
-   Create Python visualizations and interactive dashboards.
-   Reconcile key totals between the cleaned CSV and SQLite database.

## Dataset

-   Source file: `data/raw/Sample - Superstore.csv`
-   Cleaned file: `data/clean/superstore_clean.csv`
-   Inspected dataset size: 9,994 rows and 21 columns.
-   The initial inspection found no missing values and no duplicate
    rows.
-   Negative profit records were retained because they represent
    loss-making transactions.

## Tools and Technologies

-   Python 3.13
-   pandas, NumPy, Matplotlib, Seaborn
-   SQLite and SQL
-   Streamlit
-   Microsoft Power BI Desktop
-   Jupyter Notebook
-   Visual Studio Code

## Project Structure

``` text
Sales-Performance-Dashboard/
├── data/
│   ├── raw/
│   └── clean/
├── docs/
│   ├── data_dictionary.xlsx
│   ├── Sales_Performance_Dashboard_SRS.docx
│   └── Sales_Performance_Dashboard_SRS.pdf
├── notebooks/
│   └── Sales_Performance_Analysis.ipynb
├── reports/
│   ├── analysis_results/
│   ├── figures/
│   ├── data_quality_log.csv
│   ├── Data_Quality_Report.pdf
│   ├── sales_database.db
│   ├── Sales_Performance_Analysis.pdf
│   └── Sales_Performance_Dashboard_Final_Report.pdf
├── sql/
│   ├── analysis_queries.sql
│   └── schema.sql
├── src/
│   ├── clean_data.py
│   ├── create_charts.py
│   ├── dashboard.py
│   ├── export_analysis.py
│   ├── inspect_data.py
│   ├── load_database.py
│   ├── profile_data.py
│   └── validate_data.py
└── tests/
```

## Database Design

The SQLite database uses a star-schema design with: - `fact_sales` -
`dim_customer` - `dim_product` - `dim_location` - `dim_date` -
`dim_ship_mode`

## Key Performance Indicators

  KPI                       Result
  ----------------- --------------
  Total Sales         2,297,200.86
  Total Profit          286,397.02
  Total Orders               5,009
  Total Customers              793
  Quantity Sold             37,873

## Analysis and Visualizations

The project includes analysis of: - Monthly sales trend - Sales by
region - Sales by category - Top 10 products by sales - Profit by
category - Customer segment performance - Top states and sub-category
performance

Generated chart files are stored in `reports/figures/`, and exported
analysis tables are stored in `reports/analysis_results/`.

## Dashboards

### Streamlit

The Streamlit dashboard provides KPI metrics, filters for Region,
Category, and Segment, charts, a regional sales/profit table, and a data
preview.

To run the Streamlit dashboard from the project root, install the
required packages if needed and run:

``` powershell
python -m streamlit run src/dashboard.py
```

### Power BI

The Power BI report contains KPI cards, a monthly sales trend, top 10
products by sales, sales by region, and slicers for Region, Category,
and Segment. Open `Sales_Performance_Dashboard.pbix` using Microsoft
Power BI Desktop.

## Validation

The validation script compares row counts, total sales, and total profit
between the cleaned CSV and SQLite database. The recorded validation
result was: - 9,994 rows in both sources. - Sales difference:
0.000000%. - Profit difference: 0.000000%. - Both totals passed the
project's 0.1% reconciliation tolerance.

Run validation from the project root:

``` powershell
python src/validate_data.py
```

## How to Run the Main Workflow

Run these commands from the project root in PowerShell, after installing
the required Python packages:

``` powershell
python src/inspect_data.py
python src/profile_data.py
python src/clean_data.py
python src/load_database.py
python src/export_analysis.py
python src/create_charts.py
python src/validate_data.py
python -m streamlit run src/dashboard.py
```

## Documentation and Deliverables

-   Software Requirements Specification (SRS)
-   Data dictionary
-   Data quality log and report
-   Cleaned dataset
-   SQL schema and analysis queries
-   Python scripts and Jupyter notebook
-   Analysis charts and exported result tables
-   SQLite database
-   Streamlit dashboard
-   Power BI PBIX report
-   Final project report

## Notes

-   Run commands from the project root directory.
-   Keep the raw dataset unchanged; use the cleaned dataset for
    analysis.
-   A `.pbix` file must be opened with Power BI Desktop, not Visual
    Studio Code.
-   Install Python dependencies before running scripts if they are not
    already installed.
