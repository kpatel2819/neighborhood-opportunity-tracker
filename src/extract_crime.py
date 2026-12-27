import pandas as pd
import requests
from pathlib import Path
from datetime import datetime, timedelta
 
 
PAGE_SIZE = 50000
 
def extract_crime():
    url = "https://data.cityofchicago.org/resource/ijzp-q8t2.json"
    ninety_days_ago = datetime.now() - timedelta(days=90)
    date_str = ninety_days_ago.strftime('%Y-%m-%dT%H:%M:%S.000')
    rows = []
    #keeps requesting pages until one comes back short, so no reports are cut off
    while True:
        params = {
            '$where': f"date > '{date_str}'",
            '$order': 'id',
            '$limit': PAGE_SIZE,
            '$offset': len(rows)
        }
        response = requests.get(url, params=params, timeout=120)
        if response.status_code != 200:
            raise RuntimeError(f"Crime download failed ({response.status_code}): {response.text[:500]}")
        page = response.json()
        rows.extend(page)
        if len(page) < PAGE_SIZE:
            break
    if not rows:
        raise RuntimeError("Crime download returned no rows")
    df = pd.DataFrame(rows)
    return df
 
 
if __name__ == '__main__':
    df = extract_crime()
    Path('data').mkdir(exist_ok=True)
    df.to_csv('data/crime.csv', index=False)
    print(f"shape: {df.shape}")
    print(f"head : {df.head()}")
    print(f"columns: {df.columns.tolist()}")
    print(df['primary_type'].unique())
    
    
 