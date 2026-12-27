# Chicago Neighborhood Opportunity Tracker

Scores all 77 Chicago community areas from 0 to 10 on how promising they look for a new business.

Chicago publishes its crime and census data, but in separate datasets that are hard to compare by neighborhood. This project combines them into one ranked table and uses Gemini to explain the highest and lowest scores in plain English.

Example: Lake View scores 8.34 and Fuller Park scores 0.07. Adjusted for population and severity, Fuller Park's crime rate is about 5 times as high.

## How it works

Chicago Data Portal → Python → Postgres → Gemini

* **Chicago Data Portal** provides the census data and the last 90 days of crime reports
* **Python (pandas)** cleans both datasets, joins them by neighborhood and calculates the scores
* **Postgres** stores the scores, raw data and summaries
* **Gemini** suggests businesses for areas scoring 6 or higher and explains what holds back the rest, for the top 5 and bottom 5

The score is 70% safety and 30% population, each compared with the highest value in the city.

## Data problems I handled

* **Not all crimes are equal:** each report is weighted by severity, so a homicide counts for 10 and a theft for 3
* **Big neighborhoods look worse:** crime is measured per 1,000 residents instead of as a raw total
* **Mismatched neighborhood labels:** crime data uses area numbers and census data uses names, so I mapped one to the other
* **50,000-row requests:** crime reports are downloaded in pages so none are cut off
* **Repeat runs:** scores are updated and matching raw rows are replaced, so running it again doesn't create duplicates

## Run it

You'll need Python, Postgres and a Gemini API key. Create a `.env` file in the project folder with `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME=opportunity_tracker` and `GEMINI_API_KEY`.

```
pip install -r requirements.txt
createdb opportunity_tracker
psql -d opportunity_tracker -f schema.sql
python src/pipeline.py
```

## Limits

* The severity weights and 70/30 split are my own choices, not a validated model
* Rent, foot traffic and competition aren't included
* Areas with few residents but many visitors, like the Loop, can score lower than they should
* Example scores use the saved data from September 28 to December 19, 2026, so a new run will differ