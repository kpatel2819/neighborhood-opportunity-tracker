import requests
import os 
from dotenv import load_dotenv
from pathlib import Path
import pandas as pd

load_dotenv(Path(__file__).parent.parent / '.env')

def generate_summary(area_name, population, crime_rate, opportunity_score, safety_category, income_bracket):
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent"
    headers = {
        'x-goog-api-key' : os.getenv('GEMINI_API_KEY'),
        'Content-Type' : 'application/json'}
    prompt = f""" Area: {area_name}
            Population: {population}
            Weighted crime rate per 1000 residents: {crime_rate}
            Opportunity Score (0-10): {opportunity_score}
            Safety Category: {safety_category}
            Most common household income bracket: {income_bracket}
            
            
If the opportunity score is 6.0 or higher, suggest 2-3 SPECIFIC 
    types of businesses (e.g., "coffee shop," "family restaurant," 
    "fitness studio," "boutique retail," "discount grocery") that 
    would likely succeed here, grounded in the population, safety, 
    and income data.

    If the opportunity score is below 6.0, explain honestly why this 
    area may currently be a weaker choice for a new business, 
    referencing the specific data (crime rate, population, income) 
    that drives that assessment. Do not suggest specific business 
    types in this case — instead, note what would need to improve 
    (e.g., lower crime, population growth) before this area becomes 
    more viable.

    Keep the response to 3-4 sentences total."""            
    body =  {
        "contents": [
            {"parts": [{"text": prompt}]}
        ]
    }
    response = requests.post(url = url, headers = headers, json = body)
    if response.status_code != 200:
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        return None
    data = response.json()
    print(data)
    summary_text = data['candidates'][0]['content']['parts'][0]['text']
    return summary_text

def run_summaries(df):
    top_5 = df.nlargest(5, 'opportunity_score')
    bottom_5 = df.nsmallest(5, 'opportunity_score')
    areas_to_summarize = pd.concat([top_5, bottom_5])
    
    summaries = []
    for _, row in areas_to_summarize.iterrows():
        summary_text = generate_summary(
            row['community_area_name'],
            row['total_population'],
            row['weighted_crime_rate_per_1000'],
            row['opportunity_score'],
            row['safety_category'],
            row['dominant_income_bracket']
        )
        if summary_text:
            summaries.append({
                'area_name': row['community_area_name'],
                'summary_text': summary_text
            })
    
    return summaries

if __name__ == '__main__':
    summary = generate_summary("FULLER PARK", 2470, 328.45, 0.07, "High Risk", "under_25_000")
    print(summary)