import sqlite3

import pandas as pd

df = pd.read_csv("data/processed/superstore_cleaned.csv")

# Calculate overall sales, profit, profit margin, line items, and unique orders
query = """
SELECT
    COUNT(*) AS line_items,
    COUNT(DISTINCT "Order ID") AS unique_orders,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(100.0 * SUM(Profit) / SUM(Sales), 2) AS profit_margin_pct
FROM sales
"""

# Summarize sales, profit, and profit margin by category, with highest sales first
category_query = """
SELECT
    Category,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(100.0 * SUM(Profit) / SUM(Sales), 2) AS profit_margin_pct
FROM sales
GROUP BY Category
ORDER BY SUM(Sales) DESC
"""

# Find subcategories with a net loss across all categories, with largest loss first
loss_query = """
SELECT
    Category,
    "Sub-Category" AS subcategory,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit
FROM sales
GROUP BY Category, "Sub-Category"
HAVING SUM(Profit) < 0
ORDER BY SUM(Profit)
"""

# Summarize annual sales, profit, and profit margin for tables subcategory
table_year_query = """
SELECT
    SUBSTR("Order Date", 1, 4) AS order_year,
    ROUND(SUM(Sales), 2) AS total_sales,
    ROUND(SUM(Profit), 2) AS total_profit,
    ROUND(100.0 * SUM(Profit) / SUM(Sales), 2) AS profit_margin_pct
FROM sales
WHERE Category = 'Furniture' AND "Sub-Category" = 'Tables'
GROUP BY order_year
ORDER BY order_year
"""

with sqlite3.connect(":memory:") as connection:
    df.to_sql("sales", connection, index=False)
    results = pd.read_sql_query(query, connection)
    category_results = pd.read_sql_query(category_query, connection)
    loss_results = pd.read_sql_query(loss_query, connection)
    table_year_results = pd.read_sql_query(table_year_query, connection)
print(results.to_string(index=False))

print("\nSales and profit by category")
print(category_results.to_string(index=False))

print("\nSubcategories with a net loss")
print(loss_results.to_string(index=False))

print("\nTables profitablity by year")
print(table_year_results.to_string(index=False))

