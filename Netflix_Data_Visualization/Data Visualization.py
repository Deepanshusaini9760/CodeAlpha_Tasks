# =====================================================
# NETFLIX DATA VISUALIZATION PROJECT
# Author : Deepanshu Saini
# =====================================================

import pandas as pd
import matplotlib.pyplot as plt
import os

# -----------------------------------------------------
# Create Images Folder
# -----------------------------------------------------
if not os.path.exists("images"):
    os.makedirs("images")


# -----------------------------------------------------
# Load Dataset
# -----------------------------------------------------
try:
    df = pd.read_csv("netflix_titles.csv")
    print("Dataset Loaded Successfully.\n")
except FileNotFoundError:
    print("Error : netflix_titles.csv file not found.")
    exit()


# -----------------------------------------------------
# Function 1 : Movies vs TV Shows
# -----------------------------------------------------
def movies_vs_tvshows():

    content = df["type"].value_counts()

    plt.figure(figsize=(6,6))

    plt.pie(
        content,
        labels=content.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Movies vs TV Shows")

    plt.savefig("images/movies_vs_tvshows.png")

    plt.show()


# -----------------------------------------------------
# Function 2 : Top 10 Countries
# -----------------------------------------------------
def top_countries():

    country = (
        df["country"]
        .dropna()
        .str.split(", ")
        .explode()
        .value_counts()
        .head(10)
    )

    plt.figure(figsize=(10,6))

    plt.bar(country.index, country.values)

    plt.title("Top 10 Countries")

    plt.xlabel("Country")

    plt.ylabel("Number of Titles")

    plt.xticks(rotation=45)

    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()

    plt.savefig("images/top_countries.png")

    plt.show()


# -----------------------------------------------------
# Function 3 : Top Genres
# -----------------------------------------------------
def top_genres():

    genres = (
        df["listed_in"]
        .str.split(", ")
        .explode()
        .value_counts()
        .head(10)
    )

    plt.figure(figsize=(10,6))

    plt.barh(genres.index, genres.values)

    plt.title("Top 10 Netflix Genres")

    plt.xlabel("Number of Titles")

    plt.ylabel("Genre")

    plt.tight_layout()

    plt.savefig("images/top_genres.png")

    plt.show()

    

# -----------------------------------------------------
# Function 4 : Top Ratings
# -----------------------------------------------------
def top_ratings():

    ratings = df["rating"].fillna("Not Rated").value_counts().head(10)

    plt.figure(figsize=(10,6))

    plt.bar(ratings.index, ratings.values)

    plt.title("Top 10 Content Ratings")

    plt.xlabel("Ratings")

    plt.ylabel("Number of Titles")

    plt.xticks(rotation=45)

    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()

    plt.savefig("images/top_ratings.png")

    plt.show()


# -----------------------------------------------------
# Function 5 : Release Year Trend
# -----------------------------------------------------
def release_year_trend():

    release = (
        df["release_year"]
        .value_counts()
        .sort_index()
    )

    plt.figure(figsize=(12,6))

    plt.plot(
        release.index,
        release.values,
        marker="o",
        linewidth=2
    )

    plt.title("Netflix Release Year Trend")

    plt.xlabel("Release Year")

    plt.ylabel("Number of Titles")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig("images/release_year_trend.png")

    plt.show()


# -----------------------------------------------------
# Function 6 : Missing Values
# -----------------------------------------------------
def missing_values():

    missing = df.isnull().sum()

    missing = missing[missing > 0]

    plt.figure(figsize=(10,6))

    plt.bar(missing.index, missing.values)

    plt.title("Missing Values in Dataset")

    plt.xlabel("Columns")

    plt.ylabel("Missing Values")

    plt.xticks(rotation=45)

    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()

    plt.savefig("images/missing_values.png")

    plt.show()


# -----------------------------------------------------
# Main Function
# -----------------------------------------------------
def main():

    print("=" * 50)
    print("NETFLIX DATA VISUALIZATION PROJECT")
    print("=" * 50)

    movies_vs_tvshows()

    top_countries()

    top_genres()

    top_ratings()

    release_year_trend()

    missing_values()

    print("\nVisualization Completed Successfully!")
    print("Graphs are saved inside the 'images' folder.")


# -----------------------------------------------------
# Program Starts Here
# -----------------------------------------------------
if __name__ == "__main__":

    main()