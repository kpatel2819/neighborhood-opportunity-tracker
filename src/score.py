import pandas as pd

def calculate_score(df):
    df['opportunity_score'] = df['incident_count'] / df['total_population'] * 1000
    return df

if __name__ == '__main__':
    from transform import transform_census, transform_crime, merge_data
    
    census_df = pd.read_csv('data/census.csv')
    crime_df = pd.read_csv('data/crime.csv')
    
    clean_census = transform_census(census_df)
    clean_crime = transform_crime(crime_df)
    merged = merge_data(clean_census, clean_crime)
    
    scored = calculate_score(merged)
    print(scored[['community_area_name', 'total_population', 'incident_count', 'opportunity_score']].sort_values('opportunity_score', ascending=False).head(80))