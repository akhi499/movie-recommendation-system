import pickle
import pandas as pd
import requests

TMDB_API_KEY = "8463eb87716af875ef69f26fce8db4bb"

# Load saved model and movies metadata
with open('similarity_matrix.pkl', 'rb') as f:
    similarity_df = pickle.load(f)
filtered_movies = pd.read_pickle('filtered_movies.pkl')

def fetch_poster(tmdb_id):
    url = f"https://api.themoviedb.org/3/movie/{tmdb_id}"
    params = {"api_key": TMDB_API_KEY}
    response = requests.get(url, params=params)
    if response.status_code == 200:
        path = response.json().get('poster_path')
        if path:
            return f"https://image.tmdb.org/t/p/w300{path}"
    return None

def recommend_movies(movie_id, top_n=10):
    if movie_id not in similarity_df.index:
        return pd.DataFrame()
    scores = similarity_df[movie_id].sort_values(ascending=False)[1:top_n+1]
    recommended_ids = scores.index.tolist()
    recs = filtered_movies[filtered_movies['id'].isin(recommended_ids)].copy()
    recs['poster_url'] = recs['id'].apply(fetch_poster)
    return recs[['id', 'title', 'poster_url']]
