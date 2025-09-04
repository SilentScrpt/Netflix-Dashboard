import pandas as pd

# Load dataset
df = pd.read_csv('data/netflix_titles.csv')

# Display shape of the dataset (rows, columns)
print("Shape of dataset:", df.shape)

# Show column names
print("\nColumn names:")
print(df.columns)

# Show the first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Show summary info (data types, non-null counts)
print("\nDataFrame Info:")
print(df.info())

# Show number of missing values per column
print("\nMissing values per column:")
print(df.isnull().sum())
