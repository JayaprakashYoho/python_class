import pandas as pd
orders = pd.read_csv("orders.csv")
orders = orders.drop_duplicates()
orders["amount"]= orders["amount"].fillna(orders["amount"].median())
orders["order_id"]= orders["order_id"].astype(str)

customers = pd.read_csv("customers.csv")

inner = pd.merge(orders,customers, on="customer_id", how="inner")
print("inner join rows:",len(inner),"(customer 104 dropped)")

left = pd.merge(customers,orders, on="customer_id",how="left")
no_orders = left[left["order_id"].isna()]
print("no orders:", ",".join(no_orders["name"]))

outer = pd.merge(customers,orders, on="customer_id", how="outer")
no_customer = outer[outer["name"].isna()]
print("order without customer: customer_id", int(no_customer["customer_id"].iloc[0]))