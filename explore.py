# Reflection

# What is a boolean filter do? A boolean filter is a condition that evaluates to either True or False for each row in a DataFrame. It is used to filter data based on specific criteria, allowing you to select only the rows that meet those conditions.
# What's the difference between df["revenue"] and df[["revenue"]]? df["revenue"] returns a Series object containing the values of the "revenue" column, while df[["revenue"]] returns a DataFrame object containing the "revenue" column as a DataFrame. The former is a one-dimensional array-like structure, while the latter is a two-dimensional table-like structure.
# Why choose pandas over Excel for this task? Pandas is a powerful data manipulation library in Python that allows for efficient handling of large datasets, complex filtering, and advanced data analysis. It provides more flexibility and functionality compared to Excel, especially for programmatic data processing, automation, and integration with other Python libraries.



import pandas as pd

df = pd.read_csv("data/retail_sales.csv")
print(df.head())

print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2: Filter for South orders
south = df[df["region"] == "South"]
print(len(south))
print(south.head())

# Exercise 3: Find the five highest-revenue orders
top_five = df.sort_values("revenue", ascending=False).head(5)
print(top_five)

# Exercise 4: Find South orders with revenue over $1,000
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())

# Exercise 5: Calculate revenue per unit for each order
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print(df["per_unit"].mean())

# Exercise 6: Show unique regions and count orders in each
print(df["region"].unique())
print(df["region"].value_counts())

# Exercise 7: Select region, product, and revenue
selected = df[["region", "product", "revenue"]]
print(selected.shape)

# Exercise 8: Save the full DataFrame
df.to_csv("data/explored.csv", index=False)