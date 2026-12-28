import pandas as pd
import numpy as np

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Load dataset
df = pd.read_csv(BASE_DIR / "sales_data.csv")

print("Sample records:")
print(df.head())

print("Dataset information:")
df.info()

print("Statistical Summary:")
print(df.describe())

print("Columns:")
print(df.columns.tolist())

# Checking for null values
print(df.isnull().sum())

text_columns = ["Customer_ID", "Product", "Category", "City","Sales_Channel", "Payment_Method", "Order_Status"]
for col in text_columns:
    df[col] = df[col].fillna("Unknown")

df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())
df["Unit_Price_INR"] = df["Unit_Price_INR"].fillna(df["Unit_Price_INR"].median())

#Standardizing the columns values
text_columns = ["Order_ID", "Customer_ID", "Product", "Category", "City", "Sales_Channel", "Payment_Method", "Order_Status"]
for col in text_columns:
    df[col] = df[col].astype("string").str.strip()

str_columns = ["Product", "Category", "City", "Sales_Channel", "Payment_Method", "Order_Status"]
for col in str_columns:
    df[col] = df[col].str.title()

df["Order_Status"] = df["Order_Status"].replace({ "Complete": "Completed"})
df["Order_Status"] = (df["Order_Status"].astype("string").str.strip().replace("", pd.NA).fillna("Unknown"))

#Formatting date column
df["Order_Date"] = pd.to_datetime(df["Order_Date"], format="mixed", dayfirst=True, errors="coerce")

#Check  and remove duplicate values

print("Duplicate Records before cleaning:")
print(df.duplicated().sum())
print(df[df.duplicated()])
df=df.drop_duplicates()
print("Duplicate Records after cleaning:")
print(df.duplicated().sum())

# Checking invalid numerical values

print("Zero or negative quantity:")
print(df[df["Quantity"] <= 0])

print("\nNegative unit price:")
print(df[df["Unit_Price_INR"] <= 0])

print("\nNegative sales:")
print(df[df["Sales_INR"] < 0])

# Calculate sales and validate 

df["Calculated_Sales"] = (df["Quantity"] * df["Unit_Price_INR"])
df["Sales_Mismatch"] = ~np.isclose(df["Sales_INR"], df["Calculated_Sales"], rtol=1e-9, atol=0.01)

# Create validation flags

df["Invalid_Quantity"] = df["Quantity"] <= 0
df["Invalid_Unit_Price"] = df["Unit_Price_INR"] <= 0
df["Invalid_Sales"] = df["Sales_INR"] < 0
df["Invalid_Date"] = df["Order_Date"].isna()

# STEP 10: Display problematic records

problem_records = df[df["Invalid_Quantity"] | df["Invalid_Unit_Price"] |df["Invalid_Sales"] | df["Invalid_Date"] | df["Sales_Mismatch"]]

print("Records Requiring Investigation:")
print(problem_records)
print("Total Problematic Records:", len(problem_records))

# Data Quality Report

print("DATA QUALITY REPORT")

print("Total Records:", len(df))
print("Duplicate Records:", df.duplicated().sum())

print("Missing Values:")
print(df.isnull().sum())

print("Invalid Quantities:", df["Invalid_Quantity"].sum())
print("Negative Unit Prices:", df["Invalid_Unit_Price"].sum())
print("Negative Sales:", df["Invalid_Sales"].sum())
print("Invalid Dates:", df["Invalid_Date"].sum())
print("Sales Mismatches:", df["Sales_Mismatch"].sum())

# Create Analysis-Ready Dataset

analysis_df = df[(df["Quantity"] > 0) & (df["Unit_Price_INR"] > 0) & (df["Order_Date"].notna())].copy()

print("\nRecords Before Cleaning:", len(df))
print("Records After Cleaning:", len(analysis_df))
print("Records Excluded:", len(df) - len(analysis_df))

# Select Completed Orders

completed_sales_df = analysis_df[analysis_df["Order_Status"] == "Completed"].copy()

print("Total Completed Orders:", completed_sales_df["Order_ID"].nunique())
print("Total Completed Sales:", completed_sales_df["Sales_INR"].sum())

# Save all datasets

df.to_csv(BASE_DIR / "cleaned_sales_data.csv", index=False)

analysis_df.to_csv(BASE_DIR / "analysis_ready_sales_data.csv", index=False)

completed_sales_df.to_csv(BASE_DIR / "completed_sales_data.csv", index=False)

print("\nAll Datasets Saved Successfully!")