
import pandas as pd

data = pd.read_excel("raw data/customer details.xlsx")

print("Original Dataset")
print("\nDataset Information")
print(data.info())

print("\nMissing Values")
print(data.isnull().sum())

print("\nDuplicate Rows")
print(data.duplicated().sum())
data = data.drop_duplicates()

print("\nAfter Removing Duplicates")

data["Customer"] = data["Customer"].fillna("Unknown")

data["Quantity"] = data["Quantity"].fillna(1)
data["City"] = data["City"].str.strip()
data["Customer"] = data["Customer"].str.title()
data["Total"] = data["Quantity"] * data["Price"]

print("\n===== Summary Report =====")

print("Total Orders :", len(data))
print("Total Sales  :", data["Total"].sum())
print("Average Sale :", data["Total"].mean())
print("Highest Sale :", data["Total"].max())
print("Lowest Sale  :", data["Total"].min())
product_sales = data.groupby("Product")["Total"].sum()

print("\nSales by Product")
print(product_sales)

city_sales = data.groupby("City")["Total"].sum()

print("\nSales by City")
print(city_sales)

customer_sales = data.groupby("Customer")["Total"].sum()

print("\nSales by Customer")
print(customer_sales)
print(data)

data.to_excel("clean data/ouput.xlsx", index=False)

print("\nCleaned data saved successfully!")

summary = pd.DataFrame({
    "Metric": [
        "Total Orders",
        "Total Sales",
        "Average Sale",
        "Highest Sale",
        "Lowest Sale"
    ],
    "Value": [
        len(data),
        data["Total"].sum(),
        data["Total"].mean(),
        data["Total"].max(),
        data["Total"].min()
    ]
})

summary.to_excel("report/summary_report.xlsx", index=False)

print("Summary report saved successfully!")

import matplotlib.pyplot as plt

product_sales = data.groupby("Product")["Total"].sum()

plt.figure(figsize=(6,4))
product_sales.plot(kind="bar")

plt.title("Product-wise Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("clean data/charts/product_sales.png")

plt.show()

city_sales = data.groupby("City")["Total"].sum()

plt.figure(figsize=(6,6))
city_sales.plot(kind="pie", autopct="%1.1f%%")

plt.title("City-wise Sales")
plt.ylabel("")

plt.tight_layout()

plt.savefig("clean data/city_sales.png")

plt.show()