import pandas as pd

df = pd.read_csv("dataset.csv.csv")
print(df.shape)
print(df[["url", "status"]].head())
print(df["status"].value_counts())