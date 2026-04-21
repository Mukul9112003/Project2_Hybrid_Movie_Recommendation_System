import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.neighbors import NearestNeighbors
from difflib import get_close_matches

# load data
movies = pd.read_csv("data/movies.csv")
ratings = pd.read_csv("data/ratings.csv")

# preprocessing
movies['clean_title'] = movies['title'].str.replace(r"\(\d{4}\)", "", regex=True)
movies['clean_title'] = movies['clean_title'].str.lower().str.strip()
movies['genres'] = movies['genres'].str.replace("|", " ")
movies['genres'] = movies['genres'].str.lower()

movies['description'] = movies['clean_title'] + " " + movies['genres']

# ---------- CONTENT BASED ----------
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(movies["description"])
cosine = cosine_similarity(tfidf_matrix)

cosine_df = pd.DataFrame(
    cosine,
    index=movies['clean_title'],
    columns=movies['clean_title']
)

# ---------- COLLABORATIVE ----------
user_movie_matrix = ratings.pivot_table(
    index='movieId',
    columns='userId',
    values='rating'
).fillna(0)

knn = NearestNeighbors(metric='cosine', algorithm='brute')
knn.fit(user_movie_matrix.values)

distances, indices = knn.kneighbors(user_movie_matrix.values, n_neighbors=20)

movie_id_to_title = dict(zip(movies['movieId'], movies['clean_title']))
movie_name_to_id = dict(zip(movies['clean_title'], movies['movieId']))
movie_index_map = {mid: idx for idx, mid in enumerate(user_movie_matrix.index)}

# ---------- FUNCTIONS ----------

def get_content_scores(movie_name, n=20):
    movie_name = movie_name.lower().strip()
    if movie_name not in cosine_df.columns:
        return {}
    scores = cosine_df[movie_name].sort_values(ascending=False)
    return scores.iloc[1:n+1].to_dict()

def get_knn_scores(movie_name, n=20):
    match = get_close_matches(movie_name, movie_name_to_id.keys(), n=1, cutoff=0.5)
    if not match:
        return {}

    movie_id = movie_name_to_id[match[0]]
    idx = movie_index_map[movie_id]

    similar_indices = indices[idx][1:n+1]
    similar_distances = distances[idx][1:n+1]

    scores = {}
    for i, mid in enumerate(user_movie_matrix.index[similar_indices]):
        scores[movie_id_to_title[mid]] = 1 - similar_distances[i]

    return scores

def hybrid_recommend(movie_name, n=5):
    content = get_content_scores(movie_name)
    knn = get_knn_scores(movie_name)

    all_movies = set(content) | set(knn)

    scores = {}
    for m in all_movies:
        scores[m] = 0.6 * content.get(m, 0) + 0.4 * knn.get(m, 0)

    return sorted(scores, key=scores.get, reverse=True)[:n]