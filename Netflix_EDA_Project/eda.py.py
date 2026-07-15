import pandas as pd
import matplotlib.pyplot as plt

def load_dataset(path="netflix_titles.csv"):
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        print("Dataset not found!")
        return None

def dataset_summary(df):
    print("="*40)
    print("NETFLIX DATASET SUMMARY")
    print("="*40)
    print("Shape:", df.shape)
    print("\nColumns:")
    print(df.columns.tolist())
    print("\nMissing Values:")
    print(df.isnull().sum())

def plot_bar(series,title,xlabel,ylabel):
    plt.figure(figsize=(8,5))
    series.plot(kind="bar")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(axis="y",linestyle="--",alpha=0.4)
    plt.tight_layout()
    plt.show()

def content_analysis(df):
    counts=df["type"].value_counts()
    print("\nMovies vs TV Shows")
    print(counts)
    plot_bar(counts,"Netflix Content Type","Content Type","Count")

def top_countries(df):
    countries=df["country"].fillna("Unknown").value_counts().head(10)
    print("\nTop 10 Countries")
    print(countries)
    plot_bar(countries,"Top 10 Countries","Country","Titles")

def release_years(df):
    years=df["release_year"].value_counts().sort_index().tail(15)
    plot_bar(years,"Recent Release Years","Year","Titles")

def top_genres(df):
    genres=df["listed_in"].value_counts().head(10)
    print("\nTop Genres")
    print(genres)
    plot_bar(genres,"Top 10 Genres","Genre","Titles")

def top_ratings(df):
    ratings=df["rating"].fillna("Unknown").value_counts().head(10)
    print("\nTop Ratings")
    print(ratings)
    plot_bar(ratings,"Top Ratings","Rating","Titles")

def main():
    netflix_df=load_dataset()
    if netflix_df is None:
        return
    dataset_summary(netflix_df)
    content_analysis(netflix_df)
    top_countries(netflix_df)
    release_years(netflix_df)
    top_genres(netflix_df)
    top_ratings(netflix_df)

if __name__=="__main__":
    main()
