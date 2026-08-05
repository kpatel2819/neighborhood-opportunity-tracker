import pandas as pd
import requests
from pathlib import Path

def extract_census():
    url = "https://data.cityofchicago.org/resource/t68z-cikk.json"
    response = requests.get(url)
    if response.status_code != 200:
        print(f"Status code: {response.status_code}")
        print(f"Response text: {response.text[:500]}")  # first 500 chars
        print(f"Actual URL called: {response.url}")
        return None
    data = response.json()
    df = pd.DataFrame(data)
    return df

if __name__ == '__main__':
    df = extract_census()
    Path('data').mkdir(exist_ok=True)
    df.to_csv('data/census.csv', index=False)
    print(f"Saved {len(df)} rows to data/census.csv")
    print(f"shape : {df.shape}")
    print(f"head : {df.head()}")
