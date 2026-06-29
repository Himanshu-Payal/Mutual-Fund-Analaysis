import requests
import pandas as pd

url = "https://api.mfapi.in/mf/120841"

response = requests.get(url)

data = response.json()

nav_df = pd.DataFrame(data["data"])

nav_df.to_csv("data/raw/Kotak Bluechip", index=False)

print("Live NAV data downloaded successfully!")