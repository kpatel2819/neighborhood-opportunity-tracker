from transform import transform_census, transform_crime, merge_data
from score import calculate_score
from load import get_engine, load_scores, load_raw_census, load_raw_crime, load_summaries
import pandas as pd
from extract_census import extract_census
from extract_crime import extract_crime
from summarize import run_summaries

# always want to replicate api call for pipeline
def run_pipeline():
    census_df = extract_census()  
    crime_df = extract_crime()    
    clean_census = transform_census(census_df)
    clean_crime = transform_crime(crime_df)
    merged = merge_data(clean_census, clean_crime)
    scored = calculate_score(merged)
    engine = get_engine()
    load_scores(scored, engine)
    load_raw_census(clean_census, engine)
    load_raw_crime(crime_df, engine)
    summaries = run_summaries(scored)
    load_summaries(summaries, engine)
    return scored


if __name__ == '__main__':
    run_pipeline()