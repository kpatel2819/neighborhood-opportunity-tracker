import pandas as pd

 #labels and identifies category for quick read
def categorize_safety(safety_score):
    if safety_score >= 0.8:
        return "Very Safe"
    elif safety_score >= 0.6:
        return "Safe"
    elif safety_score >= 0.4:
        return "Moderately Safe"
    elif safety_score >= 0.2:
        return "Elevated Risk"
    else:
        return "High Risk"

def calculate_score(df):
    df['weighted_crime_rate_per_1000'] = df['weighted_crime_score'] / df['total_population'] * 1000
    df['population_score'] = df['total_population'] / df['total_population'].max()
    df['safety_score'] = 1 - (df['weighted_crime_rate_per_1000'] / df['weighted_crime_rate_per_1000'].max())
    df['opportunity_score'] = ((0.3 * df['population_score']) + (0.7 * df['safety_score'])) * 10
    df['safety_category'] = df['safety_score'].apply(categorize_safety)
    return df

if __name__ == '__main__':
    from transform import transform_census, transform_crime, merge_data
    census_df = pd.read_csv('data/census.csv')
    crime_df = pd.read_csv('data/crime.csv')
    clean_census = transform_census(census_df)
    clean_crime = transform_crime(crime_df)
    merged = merge_data(clean_census, clean_crime)
    scored = calculate_score(merged)

