#---REFLECTION QUESTIONS---
#1) I think dropping feels most ambigious to me because you need to be certain and confident that the column/row you're dropping is what you need to be dropping. Otherwise, there is potential for data loss.
#2) I think if someone who didn't understand coding looked at my comments they'd be able to figure out why I made the decision since I didn't do the opposite within my code nor did I use confusing/contradictory language
#3) Everything came as a string, even values that aren't suppose to such as the unit_price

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

print()
#EXCERCISE 4: Fix Types
df['order_date'] = pd.to_datetime(df['order_date'], errors = "coerce")
print(df['order_date'].isnull().sum())
df['unit_price'] = df['unit_price'].str.replace("$", "", regex= False)
df['unit_price'] = df['unit_price'].str.replace(",", "", regex= False).astype(float)
df['quantity_sold'] = df['quantity_sold'].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

print()
#EXCERCISE 5: Check Duplitcates
print(df.duplicated().sum())
df = df.drop_duplicates()
print(df.shape)

print()
#EXCERCISE 6: Describe
print(df.describe())
#The minimum unit_price being -1774.99 seems very suspicious since I can't think of any item being sold at a negatice price. This could be due to an entry error or a return value that gave back something wrong. 
#The quantity sold being 9999 is also an obvious outlier as it was a placeholder. 
df = df[df['quantity_sold'] != 9999]
#We drop the rows with quantity_sold = 9999 since they are just a placeholder

print()
#EXCERCISE 7: Save
df.to_csv("data/clean_sales.csv", index=False)
df2 = pd.read_csv("data/clean_sales.csv")
print(df2.info())
df2 = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(df2.info())