import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('data/netflix_titles.csv')  # Make sure this path is correct
    return df

df = load_data()

# Page title and layout
st.set_page_config(page_title="Netflix Dashboard", layout="wide")
st.title("🎬 Netflix Data Dashboard")
st.markdown("Basic EDA dashboard for exploring Netflix content.")

# Sidebar filter
st.sidebar.header("Filter")
selected_type = st.sidebar.multiselect("Select Type", df['type'].unique(), default=df['type'].unique())
df_filtered = df[df['type'].isin(selected_type)]

# Show data
if st.checkbox("Show Raw Data"):
    st.write(df_filtered)

# Type distribution
st.subheader("Type Distribution")
type_count = df_filtered['type'].value_counts()
st.bar_chart(type_count)

# Country distribution
st.subheader("Countries Producing Content")
top_countries = df_filtered['country'].value_counts().head()
st.bar_chart(top_countries)

# Release year distribution
st.subheader("Content by Release Year")
df_filtered['release_year'] = pd.to_datetime(df_filtered['date_added'], errors='coerce').dt.year
release_years = df_filtered['release_year'].value_counts().sort_index()
st.line_chart(release_years)

# Genre word cloud
try:
    from wordcloud import WordCloud

    st.subheader("Genre Word Cloud")
    genres = df_filtered['listed_in'].dropna().str.split(', ')
    genre_list = [genre for sublist in genres for genre in sublist]
    genre_freq = pd.Series(genre_list).value_counts().to_dict()

    wordcloud = WordCloud(width=800, height=400, background_color='black').generate_from_frequencies(genre_freq)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    st.pyplot(fig)

except ImportError:
    st.warning("Install `wordcloud` package to view the Genre Word Cloud.")
