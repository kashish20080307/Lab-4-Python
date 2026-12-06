
import pandas as pd

# Read number of students
n = int(input())

students = []

# Read student records
for i in range(n):
    data = input().split()

    name = data[0]
    mark1 = float(data[1])
    mark2 = float(data[2])
    mark3 = float(data[3])
    attendance = float(data[4])

    # Calculate average
    average = (mark1 + mark2 + mark3) / 3

    # Check pass or fail
    if mark1 >= 40 and mark2 >= 40 and mark3 >= 40 and attendance >= 75:
        result = "Pass"
    else:
        result = "Fail"

    students.append({
        "Name": name,
        "Mark1": mark1,
        "Mark2": mark2,
        "Mark3": mark3,
        "Attendance": attendance,
        "Average": average,
        "Result": result
    })

# Create Pandas DataFrame
df = pd.DataFrame(students)

# Display individual averages
print("\nStudent Averages:")
for _, row in df.iterrows():
    print(f"{row['Name']}: {row['Average']:.2f}")

# Calculate class average
class_average = df["Average"].mean()
print(f"\nClass Average: {class_average:.2f}")

# Find topper (idxmax selects first in case of a tie)
topper_index = df["Average"].idxmax()
topper = df.loc[topper_index]

print(f"Topper: {topper['Name']}")
print(f"Highest Average: {topper['Average']:.2f}")

# Count passing students
pass_count = (df["Result"] == "Pass").sum()
print(f"Number of Students Passed: {pass_count}")

# Display failed students in original order
failed_students = df.loc[df["Result"] == "Fail", "Name"].tolist()

if failed_students:
    print("Failed Students:", ", ".join(failed_students))
else:
    print("Failed Students: None")

# Save report to CSV
df.to_csv("student_report.csv", index=False)

print("\nStudent report saved successfully as student_report.csv")
