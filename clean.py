

import pandas as pd

#EXCERCISE 1: Inspect
df = pd.read_csv("data/messy_sales.csv")
print(df.info())
print(df.isnull().sum())
#Unit price is lised as str when it should be a float
#Region has 2% missing values
#Customer ID has 1% missing values

print()
#EXCERCISE 2: Standardize Column Names
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns)

print()
#EXCERCISE 3: Handle Missing Values
print(df.shape)
df['quantity_sold'] = df['quantity_sold'].fillna(df['quantity_sold'].mean())
df = df.dropna(subset = ['order_id', 'order_date'])
print(df.shape)

