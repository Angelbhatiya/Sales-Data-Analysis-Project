import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Load completed sales dataset

df = pd.read_csv(BASE_DIR / "completed_sales_data.csv")

# Convert date column into datetime format
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

print("Missing dates:", df["Order_Date"].isna().sum())
print("Date range:")
print(df["Order_Date"].min(), "to", df["Order_Date"].max())

print("\n========== OVERALL SALES ANALYSIS ==========")

print("Total Sales:", df["Sales_INR"].sum())
print("Average Sales:", df["Sales_INR"].mean())
print("Highest Sales:", df["Sales_INR"].max())
print("Lowest Sales:", df["Sales_INR"].min())
print("Total Orders:", df["Order_ID"].nunique())
print("Total Quantity Sold:", df["Quantity"].sum())

product_sales = (df.groupby("Product").agg(Total_Quantity=("Quantity", "sum"),Total_Sales=("Sales_INR", "sum"),
        Total_Orders=("Order_ID", "nunique")).sort_values(by="Total_Sales", ascending=False))

print("\n========== PRODUCT-WISE SALES ==========")
print(product_sales)

category_sales = (df.groupby("Category")["Sales_INR"].sum().sort_values(ascending=False))

print("\n========== CATEGORY-WISE SALES ==========")
print(category_sales)

city_sales = (df.groupby("City").agg(Total_Sales=("Sales_INR", "sum"),Total_Orders=("Order_ID", "nunique"))
    .sort_values(by="Total_Sales", ascending=False))

print("\n========== CITY-WISE SALES ==========")
print(city_sales)

df["Month"] = df["Order_Date"].dt.to_period("M")
monthly_sales = (df.groupby("Month")["Sales_INR"].sum())

print("\n========== MONTHLY SALES ==========")
print(monthly_sales)

# Data Visualization

plt.figure(figsize=(10, 5))
product_sales["Total_Sales"].plot(kind="bar", title="Product-wise Sales")
plt.xlabel("Product")
plt.ylabel("Sales (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
sns.barplot(x=category_sales.index, y=category_sales.values)
plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 5))
sns.barplot(x=city_sales.index, y=city_sales["Total_Sales"])
plt.title("City-wise Sales")
plt.xlabel("City")
plt.ylabel("Sales (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 5))
monthly_sales.astype(float).plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales (INR)")
plt.grid(True)
plt.tight_layout()
plt.show()