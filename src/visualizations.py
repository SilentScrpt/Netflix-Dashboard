import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Movies vs TV Shows by Year
def plot_type_by_year(df):
    import matplotlib.pyplot as plt
    import seaborn as sns

    fig, ax = plt.subplots(figsize=(12, 6))
    sns.countplot(data=df, x='release_year', hue='type', order=sorted(df['release_year'].dropna().unique()), ax=ax)
    plt.xticks(rotation=90)
    plt.title('Movies vs TV Shows by Release Year')
    plt.tight_layout()
    return fig


# Top Countries Producing Content
def plot_countries(df, n=none):
    import matplotlib.pyplot as plt
    import seaborn as sns
    country_series = df['country'].dropna().str.split(', ')
    country_list = sum(country_series.tolist(), [])
    country_df = pd.Series(country_list).value_counts().head(n)

    fig, ax = plt.subplots(figsize=(10,6))
    sns.barplot(x=country_df.values, y=country_df.index, ax=ax)
    ax.set_title(f'Top {n} Countries Producing Netflix Content')
    return fig


# Genre WordCloud
def plot_genre_wordcloud(df):
    from wordcloud import WordCloud
    import matplotlib.pyplot as plt

    genres = ', '.join(df['listed_in'].dropna().values)
    wordcloud = WordCloud(background_color='black', width=1000, height=500).generate(genres)

    fig, ax = plt.subplots(figsize=(15, 7))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    ax.set_title('Genre WordCloud')
    return fig


# Movie Duration Distribution
def plot_duration_distribution(df):
    import matplotlib.pyplot as plt
    import seaborn as sns

    movies = df[df['type'] == 'Movie']
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.histplot(movies['duration_int'].dropna(), bins=30, kde=True, ax=ax)
    ax.set_title('Movie Duration Distribution')
    ax.set_xlabel('Duration (minutes)')
    return fig

