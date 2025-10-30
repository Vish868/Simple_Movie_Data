# Simple_Movie_Data
Data Engineering Assignment: Building a Simple Movie Data Pipeline 

Brief Overview of the Solution
-------------------------------
This project implements an ETL (Extract, Transform, Load) pipeline to build a movie analytics database using data from MovieLens and OMDb API.

The pipeline performs the following steps:

Extract – Reads raw movie and rating data from the MovieLens CSV files.

Transform – Cleans and processes the data, extracts the release year from movie titles, and enriches it with additional metadata (director and IMDb rating) using the OMDb API.

Load – Stores the transformed data into a SQLite database (movies.db) using SQLAlchemy for structured querying.

After loading, several SQL queries (in queries.sql) are used to analyze the dataset, such as finding the highest-rated movies, top genres, most frequent directors, and average yearly ratings.

Setup Instructions
-------------------
Make sure your folder contains:

first you need to extract from GitHub repository link

etl.py                     (file as been uploaded ,copy the content and past it accordingly)
schema.sql                 (file as been uploaded ,copy the content and past it accordingly)
queries.sql                (file as been uploaded ,copy the content and past it accordingly)
requirements.txt

Install dependencies
--------------------
pip install -r requirements.txt

Download MovieLens Dataset
--------------------------
Go to MovieLens Dataset

Download MovieLens Latest Small Dataset (ml-latest-small.zip) → extract it into your project folder.

Your structure should look like:

project/
├── etl.py
├── .env
├── schema.sql
├── queries.sql
├── requirements.txt
├── README.md
├── movies.csv 
├── ratings.csv

requirements.txt 
-----------------
pandas                       ( should contain all this )
requests
SQLAlchemy
python-dotenv

Add Your OMDb API Key
----------------------
Open etl.py and replace this line with your key:
Create a .env File in Your Project Root

In your project folder (where etl.py is located), create a file named .env and add your OMDb API key like this:
OMDB_API_KEY = "1532d82"                                (This the API Key which i got through mail)

Download MovieLens Dataset
---------------------------
Go to MovieLens Dataset
Download MovieLens Latest Small Dataset (ml-latest-small.zip) → extract it into your project folder. 
we need only this two csv file copy and past see the project structure for the reference
movies.csv
ratings.csv

to run the etl.py file use  :     python etl.py

In your terminal
-----------------
python etl.py --movies ml-latest-small/movies.csv --ratings ml-latest-small/ratings.csv

If everything runs successfully, you’ll see:
--------------------------------------------
 Database created successfully!
 Database created at: movies.db
 
Once your database (movies.db)is successfully created by the ETL script,
------------------------------------------------------------------------
you can analyze the data by running SQL queries from the queries.sql file.
Option 1: Using DB Browser for SQLite (Recommended)
Open DB Browser for SQLite (or any SQLite client).
Click on Open Database and select the generated movies.db file.
Go to the Execute SQL tab.
Open or paste the contents of queries.sql.
to execute the queries and view results

Design Choices
---------------
SQLite used as the database for easy setup and portability.
SQLAlchemy ORM for cleaner table management and queries.
Pandas for reading, cleaning, and transforming CSV data.
OMDb API to enrich movie data with director, year, and IMDb rating.
ETL structure divided into Extract → Transform → Load for clarity and modularity.

Assumptions
-----------
Each movie title in the MovieLens dataset corresponds uniquely enough to fetch correct details from the OMDb API.
The OMDb API key is valid and has sufficient request quota.
Missing API fields (like director or IMDb rating) are stored as NULL values in the database.
The MovieLens dataset structure (column names and formatting) follows the official standard.
