import pandas as pd

df = pd.read_parquet("data/test-00000-of-00001.parquet")

# Show shape and first two rows
print(f"Rows: {len(df)}, Columns: {len(df.columns)}")
print(df.head(2).T)  # transpose to see full column content per row

