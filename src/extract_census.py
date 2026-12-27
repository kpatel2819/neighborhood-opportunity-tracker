import pandas as pd
import requests
from pathlib import Path
 
def extract_census():
    url = "https://data.cityofchicago.org/resource/t68z-cikk.json"
    response = requests.get(url, timeout=60)
    if response.status_code != 200:
        raise RuntimeError(f"Census download failed ({response.status_code}): {response.text[:500]}")
    data = response.json()
    if not data:
        raise RuntimeError("Census download returned no rows")
    df = pd.DataFrame(data)
    return df
 
if __name__ == '__main__':
    df = extract_census()
    Path('data').mkdir(exist_ok=True)
    df.to_csv('data/census.csv', index=False)
    print(f"Saved {len(df)} rows to data/census.csv")
    print(f"shape : {df.shape}")
    print(f"head : {df.head()}")
 