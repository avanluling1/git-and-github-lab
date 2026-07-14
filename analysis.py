import pandas as pd
df = pd.read_csv("Data.csv")
print("Number of Transactions:", len(df))
print("Mean Transaction Price:", df["price"].mean())
#print the largest sale:
print("Largest Transaction:", df["Price"].max())
