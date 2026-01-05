#!/usr/bin/env python3
import csv
import json
import sys

from PyMovieDb import IMDB

if len(sys.argv) < 2:
    print("Usage: python letterboxd_to_movielens.py <ratings_from_letterboxd.csv>")
    sys.exit(1)

imdb = IMDB()

headers = [
    "position",
    "Const",
    "created",
    "modified",
    "description",
    "Title",
    "Title type",
    "Directors",
    "Your Rating",
    "IMDb Rating",
    "Runtime (mins)",
    "Year",
    "Genres",
    "Num. Votes",
    "Release Date (month/day/year)",
    "URL",
]

input_file = sys.argv[1]
output_file = "ratings.csv"


def get_movie_data(title):
    # Search returns a JSON string, we need to parse it
    res = imdb.search(title)
    data = json.loads(res)
    if data.get("results"):
        return data["results"][0]
    return None


try:
    with open(input_file, mode="r", encoding="utf-8") as fin:
        reader = csv.reader(fin)
        rows = list(reader)
        if not rows:
            print("Error: Input file is empty")
            sys.exit(1)

        rows.pop(0)
        n_movies = len(rows)

    with open(output_file, mode="w", encoding="utf-8", newline="") as fout:
        writer = csv.writer(fout, quoting=csv.QUOTE_ALL)
        writer.writerow(headers)

        for idx, row in enumerate(rows):
            title = row[1]
            year = row[2]
            print(f"{idx + 1}/{n_movies}: {title}")

            movie = get_movie_data(title)

            if not movie:
                print(f"  [!] Movie not found: {title}")
                continue

            # Extract IMDb ID and URL
            movie_id = movie.get("id", "")
            movie_url = f"https://www.imdb.com/title/{movie_id}/"

            try:
                rating = int(float(row[4].strip()) * 2)
            except (ValueError, IndexError):
                rating = ""

            csv_row = [
                idx + 1,
                movie_id,
                " ",
                " ",
                " ",
                title,
                " ",
                " ",
                rating,
                " ",
                " ",
                year,
                " ",
                " ",
                " ",
                movie_url,
            ]
            writer.writerow(csv_row)

    print("\nDone! Results saved to ratings.csv")

except FileNotFoundError:
    print(f"Error: File '{input_file}' not found.")
