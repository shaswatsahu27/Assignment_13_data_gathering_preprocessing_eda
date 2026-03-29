# Task 4: API Mini Project (TMDB API)
import requests
import pandas as pd

api_key = "YOUR_TMDB_API_KEY"
url = "https://api.themoviedb.org/3/movie/popular"

params = {
    "api_key": api_key,
    "language": "en-US",
    "page": 1,
}

response = requests.get(url, params=params, timeout=20)
response.raise_for_status()

results = response.json().get("results", [])
movies = [
    {
        "title": m.get("title"),
        "release_date": m.get("release_date"),
        "rating": m.get("vote_average"),
        "popularity": m.get("popularity"),
        "vote_count": m.get("vote_count"),
    }
    for m in results
]

df_tmdb = pd.DataFrame(movies)
print(df_tmdb.head())

df_tmdb.to_csv("tmdb_movies.csv", index=False)
print("Saved tmdb_movies.csv")