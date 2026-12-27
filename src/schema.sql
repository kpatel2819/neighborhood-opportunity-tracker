CREATE TABLE IF NOT EXISTS raw_census (
    id                      SERIAL PRIMARY KEY,
    community_area_name     TEXT NOT NULL,
    total_population        INTEGER,
    acs_year                INTEGER,
    dominant_income_bracket TEXT
);
 
CREATE TABLE IF NOT EXISTS raw_crime (
    incident_id    TEXT,
    date           TEXT,
    primary_type   TEXT,
    community_area TEXT,
    latitude       TEXT,
    longitude      TEXT,
    arrest         BOOLEAN
);
 
-- area_number must be unique: load_scores() upserts on it
CREATE TABLE IF NOT EXISTS area_opportunity_scores (
    area_number                  INTEGER PRIMARY KEY,
    area_name                    TEXT NOT NULL,
    total_population             INTEGER,
    weighted_crime_score         NUMERIC,
    weighted_crime_rate_per_1000 NUMERIC,
    opportunity_score            NUMERIC,
    safety_category              TEXT,
    dominant_income_bracket      TEXT,
    updated_at                   TIMESTAMP
);
 
CREATE TABLE IF NOT EXISTS area_summaries (
    id           SERIAL PRIMARY KEY,
    area_name    TEXT NOT NULL,
    summary_text TEXT,
    created_at   TIMESTAMP DEFAULT NOW()
);
 