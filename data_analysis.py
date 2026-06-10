import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
data = pd.read_csv("students.csv")

print("===== ORIGINAL DATA =====")
print(data)

# Cleaning data
data = data.dropna()

# Summary statistics
print("\n===== SUMMARY STATISTICS =====")
print(data.describe())

# Filter students with marks > 80
top_students = data[data["Marks"] > 80]

print("\n===== STUDENTS WITH MARKS > 80 =====")
print(top_students)

# Group by department
grouped = data.groupby("Department")["Marks"].mean()

print("\n===== DEPARTMENT WISE AVERAGE =====")
print(grouped)

# Top scorer
topper = data.loc[data["Marks"].idxmax()]

print("\n===== TOP SCORER =====")
print(topper)

# Bar graph
grouped.plot(kind='bar')

plt.title("Department Wise Average Marks")
plt.xlabel("Department")
plt.ylabel("Average Marks")

plt.show()