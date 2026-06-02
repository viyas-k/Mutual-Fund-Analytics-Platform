import pandas as pd

df = pd.read_csv("data/raw/hdfc_top100_nav.csv")

print("Shape:")
print(df.shape)

print("\nData Types:")
print(df.dtypes)

print("\nFirst 5 Rows:")
print(df.head())