# Hybrid Movie Recommendation System

## Overview
This project implements a hybrid movie recommendation system that combines collaborative filtering and content-based filtering to provide personalized movie suggestions.

---

## Features

- Hybrid recommender architecture
- Collaborative filtering candidate generation
- TF-IDF content-based refinement
- Meta-ranking using SVM and Logistic Regression
- MLflow experiment tracking
- Ranking evaluation metrics
- FastAPI recommendation API
- Streamlit user interface
- Docker deployment

---

## Recommendation Pipeline

User Data → Collaborative Filtering → Candidate Movies → Content-Based Refinement → Meta Ranking (SVM) → Top-N Recommendations

---

## Evaluation Metrics

The system was evaluated using ranking metrics:

- Precision@K
- Recall@K
- NDCG@K

These metrics measure the quality of top-N recommendations.

---

## Technologies Used

- Python
- Scikit-learn
- TF-IDF Vectorization
- Logistic Regression
- Support Vector Machine
- MLflow
- FastAPI
- Streamlit
- Docker

---

## Deployment

The recommendation system exposes a FastAPI endpoint that returns top-N movie recommendations. A Streamlit interface allows users to interact with the system.

---

## Future Improvements

- Integrate deep learning recommenders
- Add user behavior tracking
- Improve cold-start recommendations
