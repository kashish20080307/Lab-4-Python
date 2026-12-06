
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Read number of sales records
n = int(input())

records = []

# Read sales data
for i in range(n):
    data = input().split()

    product = data[0]
    category = data[1]
    quantity = int(data[2])
    price = float(data[3])

    # Calculate revenue
    revenue = quantity * price

    records.append({
        "Product": product,
        "Category": category,
        "Quantity": quantity,
        "Unit_Price": price,
        "Revenue": revenue
    })

# Create Pandas DataFrame
df = pd.DataFrame(records)

# Display revenue for each record
print("\nSales Record Revenues:")
for _, row in df.iterrows():
    print(f"{row['Product']}: {row['Revenue']:.2f}")

# Calculate and display total revenue
total_revenue = df["Revenue"].sum()
print(f"\nTotal Revenue: {total_revenue:.2f}")

# Calculate product-wise total revenue
product_revenue = df.groupby("Product")["Revenue"].sum()

# Find highest revenue and resolve ties alphabetically
highest_revenue = product_revenue.max()
top_products = product_revenue[
    product_revenue == highest_revenue
].index.tolist()

top_product = sorted(top_products)[0]

print(f"Top Product: {top_product}")
print(f"Highest Product Revenue: {highest_revenue:.2f}")

# Calculate category-wise revenue in alphabetical order
category_summary = (
    df.groupby("Category")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Category")
)

print("\nCategory-wise Revenue:")
for _, row in category_summary.iterrows():
    print(f"{row['Category']}: {row['Revenue']:.2f}")

# Save category summary to CSV
category_summary.to_csv(
    "category_report.csv",
    index=False,
    float_format="%.2f"
)

# Create Seaborn bar chart
plt.figure(figsize=(9, 5))

sns.barplot(
    data=category_summary,
    x="Category",
    y="Revenue",
    order=category_summary["Category"]
)

plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.tight_layout()

# Save chart
plt.savefig("category_sales.png", dpi=300)
plt.close()

print("\nFiles saved successfully:")
print("category_report.csv")
print("category_sales.png")
