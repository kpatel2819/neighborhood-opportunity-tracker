import pandas as pd

def transform_census(df):
    df = df.rename(columns={'community_area': 'community_area_name',
                            'total_population': 'total_population',
                            'acs_year': 'acs_year'})
    df['total_population'] = pd.to_numeric(df['total_population'], errors='coerce')
    income_cols = ['under_25_000', '_25_000_to_49_999', '_50_000_to_74_999', '_75_000_to_125_000', '_125_000']
    df['dominant_income_bracket'] = df[income_cols].idxmax(axis=1)
    df = df[['community_area_name', 'total_population', 'acs_year', 'dominant_income_bracket']]
    return df
    

#shows code for every neighborhood area and its corresponding name
COMMUNITY_AREA_MAP = {
    1: "ROGERS PARK", 2: "WEST RIDGE", 3: "UPTOWN", 4: "LINCOLN SQUARE",
    5: "NORTH CENTER", 6: "LAKE VIEW", 7: "LINCOLN PARK", 8: "NEAR NORTH SIDE",
    9: "EDISON PARK", 10: "NORWOOD PARK", 11: "JEFFERSON PARK", 12: "FOREST GLEN",
    13: "NORTH PARK", 14: "ALBANY PARK", 15: "PORTAGE PARK", 16: "IRVING PARK",
    17: "DUNNING", 18: "MONTCLARE", 19: "BELMONT CRAGIN", 20: "HERMOSA",
    21: "AVONDALE", 22: "LOGAN SQUARE", 23: "HUMBOLDT PARK", 24: "WEST TOWN",
    25: "AUSTIN", 26: "WEST GARFIELD PARK", 27: "EAST GARFIELD PARK", 28: "NEAR WEST SIDE",
    29: "NORTH LAWNDALE", 30: "SOUTH LAWNDALE", 31: "LOWER WEST SIDE", 32: "LOOP",
    33: "NEAR SOUTH SIDE", 34: "ARMOUR SQUARE", 35: "DOUGLAS", 36: "OAKLAND",
    37: "FULLER PARK", 38: "GRAND BOULEVARD", 39: "KENWOOD", 40: "WASHINGTON PARK",
    41: "HYDE PARK", 42: "WOODLAWN", 43: "SOUTH SHORE", 44: "CHATHAM",
    45: "AVALON PARK", 46: "SOUTH CHICAGO", 47: "BURNSIDE", 48: "CALUMET HEIGHTS",
    49: "ROSELAND", 50: "PULLMAN", 51: "SOUTH DEERING", 52: "EAST SIDE",
    53: "WEST PULLMAN", 54: "RIVERDALE", 55: "HEGEWISCH", 56: "GARFIELD RIDGE",
    57: "ARCHER HEIGHTS", 58: "BRIGHTON PARK", 59: "MCKINLEY PARK", 60: "BRIDGEPORT",
    61: "NEW CITY", 62: "WEST ELSDON", 63: "GAGE PARK", 64: "CLEARING",
    65: "WEST LAWN", 66: "CHICAGO LAWN", 67: "WEST ENGLEWOOD", 68: "ENGLEWOOD",
    69: "GREATER GRAND CROSSING", 70: "ASHBURN", 71: "AUBURN GRESHAM", 72: "BEVERLY",
    73: "WASHINGTON HEIGHTS", 74: "MOUNT GREENWOOD", 75: "MORGAN PARK", 76: "OHARE",
    77: "EDGEWATER"
}

CRIME_SEVERITY = {
    'HOMICIDE': 10, 'CRIMINAL SEXUAL ASSAULT': 9, 'KIDNAPPING': 9, 'HUMAN TRAFFICKING': 9,
    'ROBBERY': 7, 'ASSAULT': 6, 'BATTERY': 6, 'ARSON': 6, 'SEX OFFENSE': 6, 'BURGLARY': 5,
    'MOTOR VEHICLE THEFT': 4, 'WEAPONS VIOLATION': 4, 'THEFT': 3, 'CRIMINAL DAMAGE': 3,
    'OFFENSE INVOLVING CHILDREN': 5, 'STALKING': 3, 'INTIMIDATION': 3, 'CRIMINAL TRESPASS': 2,
    'DECEPTIVE PRACTICE': 2, 'NARCOTICS': 2, 'OTHER NARCOTIC VIOLATION': 2,
    'CONCEALED CARRY LICENSE VIOLATION': 2, 'PUBLIC PEACE VIOLATION': 2,
    'INTERFERENCE WITH PUBLIC OFFICER': 2, 'LIQUOR LAW VIOLATION': 1, 'PROSTITUTION': 1,
    'OBSCENITY': 1, 'GAMBLING': 1, 'PUBLIC INDECENCY': 1, 'OTHER OFFENSE': 1, 'NON-CRIMINAL': 0
}


def transform_crime(df):
    df['severity'] = df['primary_type'].map(CRIME_SEVERITY).fillna(1)
    weighted = df.groupby('community_area')['severity'].sum().reset_index(name='weighted_crime_score')
    weighted['community_area'] = weighted['community_area'].astype(int)
    weighted['community_area_name'] = weighted['community_area'].map(COMMUNITY_AREA_MAP)
    return weighted

NAME_TO_NUMBER = {name: number for number, name in COMMUNITY_AREA_MAP.items()}

def merge_data(census_df, crime_df):
    merged_df = pd.merge(census_df, crime_df, on='community_area_name', how='left')
    merged_df['weighted_crime_score'] = merged_df['weighted_crime_score'].fillna(0)
    merged_df['community_area'] = merged_df['community_area_name'].map(NAME_TO_NUMBER)
    return merged_df


if __name__ == '__main__':
    census_df = pd.read_csv('data/census.csv')
    crime_df = pd.read_csv('data/crime.csv')
    clean_census = transform_census(census_df)
    clean_crime = transform_crime(crime_df)
    print(clean_census.head())
    print(clean_crime.head())
    merged = merge_data(clean_census, clean_crime)
    print(merged.head())
    print(f"Shape: {merged.shape}")
    print(merged[merged['community_area'].isna()])
    print(repr(merged[merged['community_area'].isna()]['community_area_name'].values))
    print(census_df.columns.tolist())

