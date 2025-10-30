

DROP TABLE IF EXISTS ratings;
DROP TABLE IF EXISTS movies;




CREATE TABLE movies (
    movieId INTEGER PRIMARY KEY,
    title TEXT,
    genres TEXT,
    director TEXT,
    imdb_rating REAL,
    year INTEGER
);



CREATE TABLE ratings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    userId INTEGER,
    movieId INTEGER,
    rating REAL,
    timestamp INTEGER,
    FOREIGN KEY (movieId) REFERENCES movies (movieId)
);

