import pandas as pd
import sqlite3
import requests
import os
import argparse
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


Base = declarative_base()

class Movie(Base):
    __tablename__ = "movies"
    movieId = Column(Integer, primary_key=True)
    title = Column(String)
    genres = Column(String)
    director = Column(String)
    imdb_rating = Column(Float)
    year = Column(Integer)

class Rating(Base):
    __tablename__ = "ratings"
    id = Column(Integer, primary_key=True, autoincrement=True)
    userId = Column(Integer)
    movieId = Column(Integer)
    rating = Column(Float)
    timestamp = Column(Integer)

def extract_data(movies_path, ratings_path):
    print(" Reading MovieLens CSV files...")
    movies = pd.read_csv(movies_path)
    ratings = pd.read_csv(ratings_path)
    return movies, ratings

def transform_data(movies, ratings):
    print(" Transforming data...")

    # Extract year from title (e.g., "Toy Story (1995)" → year=1995)
    movies["year"] = movies["title"].str.extract(r"\((\d{4})\)").astype(float)
    movies["title"] = movies["title"].str.replace(r"\s\(\d{4}\)", "", regex=True)

    return movies, ratings

def load_data_to_db(movies, ratings, db_path):
    print(" Loading data into SQLite database...")

    engine = create_engine(f"sqlite:///{db_path}")
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    movies.to_sql("movies", con=engine, if_exists="append", index=False)
    ratings.to_sql("ratings", con=engine, if_exists="append", index=False)

    print("Database created successfully!")
    print(f" Database created at: {db_path}")
    return engine

def enrich_movies(session):
    print(" Fetching OMDb data (may take a few minutes)...")
    OMDB_API_KEY = "1532d82"
    base_url = "http://www.omdbapi.com/"

    movies = session.query(Movie).filter(
        (Movie.director.is_(None)) | (Movie.imdb_rating.is_(None))
    ).all()

    total = len(movies)
    print(f"Found {total} movies to enrich.")

    for idx, movie in enumerate(movies, start=1):
        title = movie.title
        params = {"t": title, "apikey": OMDB_API_KEY}
        response = requests.get(base_url, params=params)

        if response.status_code == 200:
            data = response.json()
            if data.get("Response") == "True":
                movie.director = data.get("Director")
                movie.imdb_rating = (
                    float(data.get("imdbRating")) if data.get("imdbRating") != "N/A" else None
                )
                movie.year = movie.year or (int(data.get("Year")) if data.get("Year") else None)

        if idx % 10 == 0 or idx == total:
            print(f"{idx}/{total} movies processed...")

    session.commit()
    print("OMDb enrichment completed!")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--movies", required=True, help="Path to movies.csv")
    parser.add_argument("--ratings", required=True, help="Path to ratings.csv")
    args = parser.parse_args()

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DB_PATH = os.path.join(BASE_DIR, "movies.db")

    movies, ratings = extract_data(args.movies, args.ratings)
    movies, ratings = transform_data(movies, ratings)
    engine = load_data_to_db(movies, ratings, DB_PATH)

    Session = sessionmaker(bind=engine)
    session = Session()
    enrich_movies(session)
    session.close()

if __name__ == "__main__":
    main()
