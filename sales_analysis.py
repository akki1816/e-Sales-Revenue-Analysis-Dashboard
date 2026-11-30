
import pandas as pd
import matplotlib.pyplot as plt

# Sales and Revenue Analysis Dashboard
# Illustrative sample dataset

data = {
    "Order_ID": [
        "ORD001", "ORD002", "ORD003", "ORD004", "ORD005",
        "ORD006", "ORD007", "ORD008", "ORD009", "ORD010"
    ],
    "Product": [
        "Laptop Stand", "Headphones", "Notebook", "Keyboard",
        "Webcam", "Pen Set", "Bluetooth Speaker",
        "Wireless Mouse", "Desk Organizer", "USB-C Cable"
    ],
    "Category": [
        "Accessories", "Electronics", "Stationery", "Accessories",
        "Electronics", "Stationery", "Electronics",
        "Accessories", "Stationery", "Accessories"
    ],
    "Region": [
        "South", "North", "East", "West", "South",
        "North", "East", "West", "South", "North"
    ],
    "Quantity": [2, 3, 10, 4, 2, 8, 3, 5, 4, 6],
    "Unit_Price": [
        1200, 1800, 80, 950, 2600,
        120, 2200, 650, 450, 250
    ],
    "Discount": [
        0.05, 0.10, 0, 0.05, 0.10,
        0, 0.05, 0.10, 0, 0.05
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Calculate revenue after discount
df["Revenue"] = (
    df["Quantity"] * df["Unit_Price"] * (1 - df["Discount"])
)

# Display sales data
print("SALES AND REVENUE ANALYSIS")
print(df.to_string(index=False))

# Calculate key performance indicators
total_revenue = df["Revenue"].sum()
total_orders = df["Order_ID"].nunique()
total_quantity = df["Quantity"].sum()

best_product = df.loc[
    df["Revenue"].idxmax(), "Product"
]

print("\nKEY PERFORMANCE INDICATORS")
print("Total Revenue: Rs.", round(total_revenue, 2))
print("Total Orders:", total_orders)
print("Total Quantity Sold:", total_quantity)
print("Top Revenue Product:", best_product)

# Product-wise revenue chart
product_revenue = df.groupby("Product")["Revenue"].sum()

plt.figure(figsize=(10, 5))
product_revenue.plot(kind="bar")
plt.title("Sales Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("sales_revenue_chart.png")
plt.show()

# Region-wise revenue chart
region_revenue = df.groupby("Region")["Revenue"].sum()

plt.figure(figsize=(7, 5))
region_revenue.plot(kind="bar")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue (INR)")
plt.tight_layout()
plt.savefig("region_revenue_chart.png")
plt.show()

# Monthly revenue chart
monthly_revenue = {
    "January": 7140,
    "February": 4410,
    "March": 5640,
    "April": 9195,
    "May": 3225
}

plt.figure(figsize=(8, 5))
plt.plot(
    list(monthly_revenue.keys()),
    list(monthly_revenue.values()),
    marker="o"
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (INR)")
plt.grid(True)
plt.tight_layout()
plt.savefig("monthly_revenue_chart.png")
plt.show()

print("\nAnalysis completed successfully!")
