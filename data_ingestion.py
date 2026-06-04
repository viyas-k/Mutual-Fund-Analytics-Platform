from pathlib import Path
import pandas as pd

raw_folder = Path("data/raw")

for file in raw_folder.glob("*.csv"):
    print("\n" + "=" * 60)
    print("FILE:", file.name)

    try:
        df = pd.read_csv(file)

        print("Shape:", df.shape)

        print("\nColumns:")
        print(df.columns.tolist())

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

    except Exception as e:
        print("Error reading file:", e)