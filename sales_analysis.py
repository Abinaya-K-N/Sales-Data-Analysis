import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("sales_data - Copy.csv")
print("Data Loaded Successfully\n")
print(df.head())

# Explore data
print("\nShape:", df.shape)
print("\nColumns:", df.columns)
print("\nInfo:")
print(df.info())

# Clean data
df = df.drop_duplicates()
df['Quantity'] = df['Quantity'].fillna(0)
df['Total_Sales'] = df['Total_Sales'].fillna(df['Quantity'] * df['Price'])

print("\nAfter Cleaning:")
print(df)

# Analysis
total_revenue = df['Total_Sales'].sum()
total_quantity = df['Quantity'].sum()
average_sale = df['Total_Sales'].mean()

best_product = df.groupby('Product')['Quantity'].sum().idxmax()
top_revenue_product = df.groupby('Product')['Total_Sales'].sum().idxmax()

print("\n------ SALES REPORT ------")
print("Total Revenue:", total_revenue)
print("Total Quantity Sold:", total_quantity)
print("Average Sale Value:", round(average_sale, 2))
print("Best Selling Product:", best_product)
print("Highest Revenue Product:", top_revenue_product)
print("---------------------------")

# Create visualizations folder if not exists
import os
if not os.path.exists("visualizations"):
    os.mkdir("visualizations")

# Bar chart
product_sales = df.groupby('Product')['Total_Sales'].sum()
product_sales.plot(kind='bar')
plt.title("Product vs Total Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/product_sales_bar.png")
plt.close()

# Pie chart
product_quantity = df.groupby('Product')['Quantity'].sum()
product_quantity.plot(kind='pie', autopct='%1.1f%%')
plt.title("Product-wise Quantity Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/product_quantity_pie.png")
plt.close()

print("\nCharts saved in 'visualizations' folder")
