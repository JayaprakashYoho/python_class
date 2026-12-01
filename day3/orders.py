import pandas as pd
df = pd.read_csv("orders.csv")

missing = df.isna().sum()
dups = df.duplicated().sum()
print("missing: amount",missing["amount"], "|duplicate:",dups)

df = df.drop_duplicates()
median=df["amount"].median()
df["amount"]=df["amount"].fillna(median)
print("median used:",median)

df["amount"] = pd.to_numeric(df["amount"])
df["order_id"] = df["order_id"].astype(str)

result = df.groupby("customer_id").agg(
    total=("amount","sum"),
    orders=("order_id","count")
)
print(result)