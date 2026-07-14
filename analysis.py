import pandas as pd
df = pd.read_csv("Data.csv")
print("Number of Rows:", len(df))
print("Mean price:", df["price"].mean())
