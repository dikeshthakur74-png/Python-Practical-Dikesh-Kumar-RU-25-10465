# Name: Dikesh Kumar | Roll No: RU-25-10465 | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd

data = [
    [1001, "2026-01-01", "North", "Electronics", "Mouse", 2, 500],
    [1002, "2026-01-02", "South", "Furniture", "Chair", 1, 2500],
    [1003, "2026-01-03", "East", "Electronics", "Keyboard", 3, 900],
    [1004, "2026-01-04", "West", "Stationery", "Notebook", 5, 50],
    [1005, "2026-01-05", "North", "Furniture", "Table", 1, 5000],
    [1006, "2026-01-06", "South", "Electronics", "Monitor", 2, 7000],
    [1007, "2026-01-07", "East", "Stationery", "Pen", 10, 20],
    [1008, "2026-01-08", "West", "Furniture", "Shelf", 1, 3000],
    [1009, "2026-01-09", "North", "Electronics", "Mouse", None, 500],
    [1010, "2026-01-10", "South", "Stationery", "Notebook", 4, None],
    [1011, "2026-01-11", "East", "Furniture", "Chair", 2, 2500],
    [1012, "2026-01-12", "West", "Electronics", "Keyboard", 1, 900],
    [1013, "2026-01-13", "North", "Stationery", "Pen", 8, 20],
    [1014, "2026-01-14", "South", "Furniture", "Table", 1, 5000],
    [1015, "2026-01-15", "East", "Electronics", "Monitor", 1, 7000],
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # add 2 duplicate rows

print("Original data shape:", df.shape)
df = df.drop_duplicates().copy()

# Fill numeric missing values with median; text values with mode if present.
for column in ["Units_Sold", "Unit_Price"]:
    df[column] = df[column].fillna(df[column].median())
for column in ["Region", "Category", "Product"]:
    df[column] = df[column].fillna(df[column].mode()[0])

# Series arithmetic and index alignment.
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units.mul(prices)

print("\\nCleaned data:")
print(df.to_string(index=False))
print("\\nRows using loc:")
print(df.loc[df["Region"] == "North", ["Order_ID", "Total_Sales"]])
print("\\nFirst 5 rows using iloc:")
print(df.iloc[:5])

print("\\nGrouped by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\\nGrouped by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\\nDescribe:")
print(df.describe(include="all").to_string())

df.to_csv("cleaned_sales.csv", index=False)
print("\\nSaved cleaned_sales.csv")
