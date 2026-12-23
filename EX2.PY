import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SALES_CSV = BASE_DIR / "sales.csv"

# Load dataset
if not SALES_CSV.is_file():
    raise FileNotFoundError(f"Sales dataset not found: {SALES_CSV}")

df = pd.read_csv(SALES_CSV)
print("Original Dataset:")
print(df)

# Inspect dataset
print("\nDataset Information:")
print(df.info())
print("\nDataset Description:")
print(df.describe())

# Handle missing values
for column in ("Quantity", "Price"):
    df[column] = pd.to_numeric(df[column], errors="coerce")
    column_mean = df[column].mean()
    df[column] = df[column].fillna(column_mean).fillna(0).round().astype(int)

# Remove duplicates
df = df.drop_duplicates().reset_index(drop=True)

# Calculate sales
df["Sales"] = df["Quantity"] * df["Price"]
print("\nCleaned Dataset:")
print(df)

# Filter data
print("\nFiltered Data:")
print(df[df["Sales"] > 100])

# Sort data
print("\nSorted Data:")
print(df.sort_values(by="Sales", ascending=False))

# Group and aggregate
print("\nCategory-wise Sales:")
print(df.groupby("Category")["Sales"].sum())

# NumPy vectorised calculation
quantity = np.array(df["Quantity"])
price = np.array(df["Price"])
result = quantity * price
print("\nNumPy Result:")
print(result)

# Python loop calculation
result2 = []
for quantity_value, price_value in zip(df["Quantity"], df["Price"]):
    result2.append(quantity_value * price_value)
print("\nPython Loop Result:")
print(result2)
