import pandas as pd

def clean_data(df):
    df = df.copy()
    
    # Drop rows where title is missing (critical)
    df.dropna(subset=['title'])
    
    # Fill missing values
    df['director'].fillna('Unknown')
    df['cast'].fillna('Not specified')
    df['country'].fillna('Not specified')
    df['rating'].fillna('Not rated')

    
    df['date_added'] = pd.to_datetime(df['date_added'].str.strip(), errors='coerce')
    
    # Extract month and year added
    df['year_added'] = df['date_added'].dt.year
    df['month_added'] = df['date_added'].dt.month

    # Split duration into time and units
    df['duration_int'] = df['duration'].str.extract(r'(\d+)').astype('float')
    df['duration_type'] = df['duration'].str.extract(r'([a-zA-Z]+)')

    return df
