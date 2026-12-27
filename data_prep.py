import pandas as pd

print("Data slice ho rha hai, wait kar bhai...")

df = pd.read_csv("order_products__prior.csv", nrows=3000000)
df.to_csv("sliced_order_products.csv", index=False)
print("Done! Sliced CSV ready hai database mei load hone k liye.")