
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read input
n = int(input())

records = []

for i in range(n):
    label, sales = input().split()
    records.append([label, float(sales)])

# Create DataFrame
df = pd.DataFrame(records, columns=["Label", "Sales"])

# Calculate total sales
total_sales = df["Sales"].sum()

# Find highest sales (first occurrence in case of tie)
top_index = df["Sales"].idxmax()
top_label = df.loc[top_index, "Label"]

# Display results
print(f"Total Sales: {total_sales:.2f}")
print(f"Highest Sales: {top_label}")

# Matplotlib Line Chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Seaborn Bar Chart
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Label", y="Sales")
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()
