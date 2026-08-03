import pandas as pd
import requests
from pathlib import Path


def extract_crime():
    url = "https://data.cityofchicago.org/resource/ijzp-q8t2.json"
    params = {'$limit' : 2000}
    response = requests.get(url, params=params)
    if response.status_code != 200:
        print(f"status code: {response.status_code}")
        print(f"response text: {response.text[:500]}") 
        print(f"actual url called: {response.url}")
        return None
    data = response.json()
    df = pd.DataFrame(data)
    return df


if __name__ == '__main__':
    df = extract_crime()
    Path('data').mkdir(exist_ok=True)
    df.to_csv('data/crime.csv', index=False)
    print(f"shape: {df.shape}")
    print(f"head : {df.head()}")
    print(f"columns: {df.columns.tolist()}")
