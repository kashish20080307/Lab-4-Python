
import pandas as pd

n = int(input())

records = []

for i in range(n):
    category, value = input().split()
    records.append([category, value])

# Create DataFrame
df = pd.DataFrame(records, columns=["category", "value"])

# Convert values into numeric data
df["value"] = pd.to_numeric(df["value"], errors="coerce")

# Count missing values
missing_count = int(df["value"].isna().sum())

# Calculate category-wise mean
category_means = df.groupby("category")["value"].transform("mean")

# Replace missing values with category mean
df["value"] = df["value"].fillna(category_means)

# Display number of filled values
print("Missing Values Filled:", missing_count)

# Display final category averages alphabetically
averages = df.groupby("category")["value"].mean().sort_index()

for category, avg in averages.items():
    print(f"{category}: {avg:.2f}")

# Save cleaned records
df.to_csv("cleaned_data.csv", index=False)
