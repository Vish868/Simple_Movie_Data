

--  Which movie has the highest average rating?
SELECT
    m.title,
    ROUND(AVG(r.rating), 2) AS avg_rating
FROM ratings r
JOIN movies m ON m.movieId = r.movieId
GROUP BY m.movieId
ORDER BY avg_rating DESC
LIMIT 1;


--  What are the top 5 movie genres that have the highest average rating?
SELECT
    g AS genre,
    ROUND(AVG(r.rating), 2) AS avg_rating
FROM (
    SELECT
        movieId,
        TRIM(value) AS g
    FROM movies,
    json_each('["' || REPLACE(genres, '|', '","') || '"]')
) genre_split
JOIN ratings r ON r.movieId = genre_split.movieId
GROUP BY genre_split.g
ORDER BY avg_rating DESC
LIMIT 5;


--  Who is the director with the most movies in this dataset?
SELECT
    director,
    COUNT(*) AS total_movies
FROM movies
WHERE director IS NOT NULL
GROUP BY director
ORDER BY total_movies DESC
LIMIT 1;


--  What is the average rating of movies released each year?
SELECT
    m.year,
    ROUND(AVG(r.rating), 2) AS avg_rating
FROM ratings r
JOIN movies m ON m.movieId = r.movieId
WHERE m.year IS NOT NULL
GROUP BY m.year
ORDER BY m.year;

