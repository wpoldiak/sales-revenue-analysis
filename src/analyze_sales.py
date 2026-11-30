# Analyze sales data and print summary statistics
import pandas as pd

df = pd.read_csv("data/processed/superstore_cleaned.csv")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
unique_orders = df["Order ID"].nunique()
profit_margin = total_profit / total_sales

print(f"Line items: {len(df):,}")
print(f"Total sales: ${total_sales:,.2f}")
print(f"Total profit: ${total_profit:,.2f}")
print(f"Unique orders: {unique_orders:,}")
print(f"Profit margin: {profit_margin:.2%}")

# Finds sales and profit by category and calculates profit margin
category_summary = (
    df.groupby("Category")[["Sales", "Profit"]]
    .sum()
    .sort_values("Sales", ascending=False)
)

category_summary["Profit Margin"] = (
    category_summary["Profit"] / category_summary["Sales"]
)

print("\nSales and profit by category")
print(category_summary.to_string(formatters={
    "Sales": "${:,.2f}".format,
    "Profit": "${:,.2f}".format,
    "Profit Margin": "{:.2%}".format,
}))

# Creates new dataframe with only furniture category and groups by subcategory to get sales and profit
furniture = df.loc[df["Category"] == "Furniture"]

furniture_summary = (
    furniture.groupby("Sub-Category")[["Sales", "Profit"]]
    .sum()
    .sort_values("Profit")
)

furniture_summary["Profit Margin"] = (
    furniture_summary["Profit"] / furniture_summary["Sales"]
)

print("\nFurniture sales and profit by subcategory")
print(furniture_summary.to_string(formatters={
    "Sales": "${:,.2f}".format,
    "Profit": "${:,.2f}".format,
    "Profit Margin": "{:.2%}".format,
}))

# Creates new dataframe with only tables subcategory and groups by discount to get sales and profit
tables = furniture.loc[furniture["Sub-Category"] == "Tables"]

table_discounts = tables.groupby("Discount").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Line_Items=("Row ID", "size"),
)

table_discounts["Profit Margin"] = (
    table_discounts["Profit"] / table_discounts["Sales"]
)
table_discounts.index = table_discounts.index.map("{:.0%}".format)

print("\nTables profitability by discount level")
print(table_discounts.to_string(formatters={
    "Sales": "${:,.2f}".format,
    "Profit": "${:,.2f}".format,
    "Profit Margin": "{:.2%}".format,
}))

tables_at_40 = tables.loc[tables["Discount"] == 0.40]

product_summary = (
    tables_at_40.groupby(["Product ID", "Product Name"])
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Line_Items=("Row ID", "size"),
    )
    .sort_values("Profit")
)

print("\nFive lowest-profit table products at a 40% discount")
print(product_summary.head(5).to_string(formatters={
    "Sales": "${:,.2f}".format,
    "Profit": "${:,.2f}".format,
}))