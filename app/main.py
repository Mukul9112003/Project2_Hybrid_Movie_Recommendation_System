from fastapi import FastAPI
from app.model import get_content_scores, get_knn_scores, hybrid_recommend

app = FastAPI(title="Movie Recommender API")

@app.get("/")
def home():
    return {"message": "Movie Recommendation API Running"}

@app.get("/content")
def content(movie: str):
    return get_content_scores(movie)

@app.get("/collaborative")
def collaborative(movie: str):
    return get_knn_scores(movie)

@app.get("/hybrid")
def hybrid(movie: str):
    return hybrid_recommend(movie)