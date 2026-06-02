import requests
import pandas as pd

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    nav_df = pd.DataFrame(data["data"])

    nav_df.to_csv(
        "data/raw/hdfc_top100_nav.csv",
        index=False
    )

    print("CSV saved successfully!")
    print("Rows:", nav_df.shape[0])
    print("Columns:", nav_df.shape[1])
    print(nav_df.head())

else:
    print("API Request Failed")