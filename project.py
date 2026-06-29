import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split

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


# print(df["property_type"].describe())
# print(df["city"].describe())
# print(df["purpose"].describe())


# print(df[["city" , "price"]].corr())
# print(df[["price" , "property_type"]].corr())
# print(df[["price" ,"purpose"]].corr())
# print(df.groupby("purpose")["price"].mean())
# print(df.groupby("purpose")["price"].median())

# print(df["city"].value_counts())
# print(df.groupby("city")["price"].mean())

# print(df)
# plt.bar(counts.index , counts.values)
# plt.xlabel("Purpose")
# plt.ylabel("Count")
# plt.title("Purpose Distribution")
# plt.show()

# print(df[df["bedrooms"]==0].value_counts().sort_values())
# print(df["bedrooms"].value_counts())
df.drop_duplicates(inplace=True)

print(df.shape)

print(df[df.isnull().any(axis=1)].shape)

x_train , x_test , y_train , y_test = train_test_split(x , y, test_size = 0.2 , random_state=42)