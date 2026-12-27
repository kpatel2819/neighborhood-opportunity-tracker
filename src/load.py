import pandas as pd
from pathlib import Path 
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os
 
load_dotenv(Path(__file__).parent.parent / '.env')
#reads env file and loads into enviroment
 
def get_engine():
    user = os.getenv('DB_USER')
    password = os.getenv('DB_PASSWORD')
    host = os.getenv('DB_HOST')
    port = os.getenv('DB_PORT')  
    db = os.getenv('DB_NAME')  
 
    connection_string = f"postgresql://{user}:{password}@{host}:{port}/{db}"
    engine = create_engine(connection_string)
    return engine
 
def load_scores(df, engine):
    with engine.begin() as conn:
        for _, row in df.iterrows():
            row_dict = row.to_dict()
            row_dict['area_name'] = row_dict['community_area_name']
            row_dict['area_number'] = row_dict['community_area']
            conn.execute(text("""
            INSERT INTO area_opportunity_scores (area_name, area_number, total_population, weighted_crime_score, weighted_crime_rate_per_1000, opportunity_score, safety_category, dominant_income_bracket, updated_at)
            VALUES (:area_name, :area_number, :total_population, :weighted_crime_score, :weighted_crime_rate_per_1000, :opportunity_score, :safety_category, :dominant_income_bracket, NOW())
            ON CONFLICT (area_number) 
            DO UPDATE SET
                total_population = EXCLUDED.total_population,
                weighted_crime_score = EXCLUDED.weighted_crime_score,
                weighted_crime_rate_per_1000 = EXCLUDED.weighted_crime_rate_per_1000,
                opportunity_score = EXCLUDED.opportunity_score,
                safety_category = EXCLUDED.safety_category,
                dominant_income_bracket = EXCLUDED.dominant_income_bracket,
                updated_at = NOW();
            """), row_dict)
    print(f'Upserted {len(df)} rows into area_opportunity_scores')
 
#raw tables and summaries: delete the rows being replaced, then insert, in one transaction
def load_raw_census(df, engine):
    with engine.begin() as conn:
        for _, row in df.iterrows():
            row_dict = row.to_dict()
            conn.execute(text("""
            DELETE FROM raw_census
            WHERE community_area_name = :community_area_name
            AND CAST(acs_year AS TEXT) = CAST(:acs_year AS TEXT)
            """), row_dict)
            conn.execute(text("""
            INSERT INTO raw_census (community_area_name, total_population, acs_year, dominant_income_bracket)
            VALUES (:community_area_name, :total_population, :acs_year,:dominant_income_bracket)
            """), row_dict)
    print(f'Loaded {len(df)} rows into raw_census')
 
def load_raw_crime(df, engine):
    df = df.rename(columns={'id': 'incident_id'})
    df = df[['incident_id', 'date', 'primary_type', 'community_area', 'latitude', 'longitude', 'arrest']]
    incident_ids = df['incident_id'].astype(str).tolist()
    with engine.begin() as conn:
        conn.execute(text("""
        DELETE FROM raw_crime
        WHERE CAST(incident_id AS TEXT) IN (SELECT unnest(CAST(:incident_ids AS TEXT[])))
        """), {'incident_ids': incident_ids})
        df.to_sql('raw_crime', conn, if_exists='append', index=False)
    print(f"Loaded {len(df)} rows into raw_crime")
    
def load_summaries(summaries, engine):
    with engine.begin() as conn:
        for summary in summaries:
            conn.execute(text("DELETE FROM area_summaries WHERE area_name = :area_name"), summary)
            conn.execute(text("""
                INSERT INTO area_summaries (area_name, summary_text)
                VALUES (:area_name, :summary_text)
            """), summary)
    print(f"Loaded {len(summaries)} summaries into area_summaries")
 
if __name__ == '__main__':
    from transform import transform_census, transform_crime, merge_data
    from score import calculate_score
    census_df = pd.read_csv('data/census.csv')
    crime_df = pd.read_csv('data/crime.csv')
    clean_census = transform_census(census_df)
    clean_crime = transform_crime(crime_df)
    merged = merge_data(clean_census, clean_crime)
    scored = calculate_score(merged)
    engine = get_engine()
    load_scores(scored, engine)
    load_raw_census(clean_census, engine)
    load_raw_crime(crime_df, engine)
    print("check dbeaver for results")
        