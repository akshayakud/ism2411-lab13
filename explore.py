
# Self-Assessment
# 1. A boolean filter checks each row and keeps only the rows that meet a condition.
# 2. df["revenue"] returns a Series, while df[["revenue"]] returns a DataFrame. This matters when selecting columns for further DataFrame operations.
# 3. Pandas makes it easier to analyze large amounts of data quickly and repeat the same analysis without manually sorting and filtering in Excel.

import pandas as pd

# Exercise 1
df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2
south = df[df['region'] == 'South']

print(len(south))
print(south.head())

# Exercise 3
print(df.sort_values('revenue', ascending=False).head(5))

# Exercise 4
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())

# Exercise 5
df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print(df['per_unit'].mean())

# Exercise 6
print(df['region'].unique())
print(df['region'].value_counts())

# Exercise 7
selected = df[['region', 'product', 'revenue']]

print(selected.shape)

# Exercise 8
df.to_csv('data/explored.csv', index=False)
