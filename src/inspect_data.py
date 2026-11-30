import pandas as pd

# Load the Excel dataset
df = pd.read_excel("data/raw/sample_-_superstore.xls")

# 1. Display the first 5 rows
print("\n--- FIRST 5 ROWS ---")
print(df.head())

# 2. Display all column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# 3. Display dataset dimensions
print("\n--- DATASET SIZE ---")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# 4. Check data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# 5. Check missing values
print("\n--- MISSING VALUES BY COLUMN ---")
print(df.isnull().sum())

print("\n--- TOTAL MISSING VALUES ---")
print(df.isnull().sum().sum())

print("\n--- ROWS WITH MISSING VALUES ---")
print(df[df.isnull().any(axis=1)].head(10))

# 6. Check for duplicate records
# Exact duplicates
print("\n--- EXACT DUPLICATES ---")
print("Exact duplicates:", df.duplicated().sum())

# Duplicates excluding Row ID
print("\n--- DUPLICATES EXCLUDING ROW ID ---")
duplicates = df.duplicated(
    subset=df.columns.drop("Row ID")
)
print("Duplicate rows:", duplicates.sum())

# Repeated Order IDs
print("\n--- ORDER ID CHECK ---")
print("Repeated Order IDs:", df["Order ID"].duplicated().sum())
print("Unique orders:", df["Order ID"].nunique())

print("\n--- SAMPLE DUPLICATE RECORDS ---")
print(df[duplicates].head(10).to_string())

# 7. Statistical summary
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

# Display rows that match except for Row ID
comparison_columns = df.columns.drop("Row ID")
matching_rows = df.duplicated(subset=comparison_columns, keep=False)

print("\nRows that match except for Row ID:")
print(df.loc[matching_rows].sort_values(["Order ID", "Row ID"]).to_string(index=False))

# Clean the dataset by removing duplicates based on all columns except "Row ID"
cleaned_df = df.drop_duplicates(subset=comparison_columns, keep="first")

print(f"\nOriginal rows: {len(df):,}")
print(f"Cleaned rows: {len(cleaned_df):,}")
print(f"Rows removed: {len(df) - len(cleaned_df):,}")

# Save the cleaned dataset to a CSV file
from pathlib import Path

output_path = Path("data/processed/superstore_cleaned.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

cleaned_df.to_csv(output_path, index=False)
print(f"\nSaved cleaned data to {output_path}")
