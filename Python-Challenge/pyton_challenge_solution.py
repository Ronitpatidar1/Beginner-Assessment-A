import numpy as np
import pandas as pd

# Load the CSV
df = pd.read_csv(
    r"C:\Users\Lenovo\Desktop\Beginner-Assessment-A\Python-Challenge\sales_data.csv",
    header=0,
    names=["Order_ID", "Product", "Quantity_Ordered", "Price_Each",
           "Order_Date", "Purchase_Address", "City", "Pincode"]
)

print(df.head())

df.columns = df.columns.str.replace(" ", "_")

df["Purchase_Address"] = (
    df["Purchase_Address"].astype(str) + ", " +
    df["City"].astype(str) + ", " +
    df["Pincode"].astype(str)
)
df.drop(columns=["City", "Pincode"], inplace=True)

# Drop rows where Order_ID or Product is missing
df.dropna(subset=["Order_ID", "Product"], inplace=True)

# Fill missing Price values with mean price of that product
df["Price_Each"] = df["Price_Each"].fillna(
    df.groupby("Product")["Price_Each"].transform("mean")
)

# Convert Date column to datetime
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

# Total Sales
df["Total_Sales"] = df["Quantity_Ordered"] * df["Price_Each"]

# Revenue per month
df["Month"] = df["Order_Date"].dt.month
monthly_revenue = df.groupby("Month")["Total_Sales"].sum()
print(monthly_revenue)

# Best-selling product (by quantity) for each month
monthly_qty = df.groupby(["Month", "Product"])["Quantity_Ordered"].sum()
best_per_month = monthly_qty.groupby("Month").idxmax()
print(best_per_month)

# Save cleaned dataset
df.to_csv("cleaned_sales.csv", index=False)