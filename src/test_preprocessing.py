import pandas as pd
from preprocessing import clean_data

# Load the original dataset
df = pd.read_csv('data/netflix_titles.csv')

# Apply the cleaning function
df_clean = clean_data(df)

# Show cleaned DataFrame sample
print(df_clean.head())

# Optional: check nulls to confirm cleaning
print("\nMissing values after cleaning:\n")
print(df_clean.isnull().sum())
