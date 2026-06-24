import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("House_Price_Unclean_Dataset.csv")
# print(df.price.sort_values(ascending=False).head())
# print(df["purpose"].value_counts())
# print(df.purpose.sort_values(ascending=False).head())
# print(df.city.sort_values(ascending=False).head())
# print(df.location.sort_values(ascending=False).head())
# print(df.property_type.sort_values(ascending=False).head())
# print(df.Area_in_Marla.sort_values(ascending=False).head())
# print((df["Area_in_Marla"] < 0).sum())
# print((df["baths"] < 0).sum())
# print((df["bedrooms"] < 0).sum())
# print(df["Area_in_Marla"].max())
# print(df["price"].max())


# print(df["price"].describe())
# print(df["Area_in_Marla"].describe())

# print(df[["price" ,"Area_in_Marla"]].corr())
