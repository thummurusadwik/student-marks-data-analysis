import pandas as pd

# Load CSV file
data = pd.read_csv("students.csv")

print("Student Data:\n")
print(data)

# Calculate averages
data["Average"] = data[["Maths", "Science", "English"]].mean(axis=1)

print("\nAverage Marks:\n")
print(data[["Name", "Average"]])

# Overall statistics
print("\nClass Statistics:")
print("Highest Average:", data["Average"].max())
print("Lowest Average:", data["Average"].min())
print("Class Average:", data["Average"].mean())