import pandas as pd
from preprocessing import clean_data
from visualizations import (
    plot_type_by_year,
    plot_top_countries,
    plot_genre_wordcloud,
    plot_duration_distribution
)

# Load and clean
df = pd.read_csv('data/netflix_titles.csv')
df_clean = clean_data(df)

# Run visualizations
plot_type_by_year(df_clean)
plot_top_countries(df_clean)
plot_genre_wordcloud(df_clean)
plot_duration_distribution(df_clean)
