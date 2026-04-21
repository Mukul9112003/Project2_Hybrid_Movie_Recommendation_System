#  Hybrid Movie Recommendation System

This project is a simple attempt to build a **real-world movie recommendation system** and take it beyond just a notebook.

Instead of stopping at model building, I focused on making it usable — by exposing it through an API, adding a UI, and deploying it using Docker.

The system combines multiple recommendation techniques to give better results rather than relying on just one approach.

---

##  What this project does

You can enter a movie name and get recommendations using:

* Content-based filtering (based on movie details)
* Collaborative filtering (based on user ratings)
* A hybrid approach (combining both)

It also handles slightly incorrect inputs using fuzzy matching.

---

##  How it works (in simple terms)

* **Content-Based Filtering**
  Looks at movie titles and genres, converts them into numerical form using TF-IDF, and finds similar movies using cosine similarity.

* **Collaborative Filtering**
  Uses user rating patterns and finds similar movies using KNN.

* **Hybrid Model**
  Combines both scores:

  Final Score = 0.6 × Content + 0.4 × Collaborative

---

## 🛠️ Tech Used

* Python
* Pandas, Scikit-learn
* FastAPI (for backend)
* Streamlit (for UI)
* Docker (for deployment)

---

## 📂 Project Structure

```
movie-recommender/
│
├── app/
│   ├── main.py
│   ├── model.py
│
├── data/
│   ├── movies.csv
│   ├── ratings.csv
│
├── streamlit_app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
```

---

##  Running the project locally

### Option 1: Using Docker (recommended)

```bash
docker-compose up --build
```

Then open:

* API docs → http://localhost:8000/docs
* UI → http://localhost:8501

---

## 🐳 Docker Image (Pull and Run)

If you don’t want to build locally, you can directly pull the image:

 **Docker Hub Link:**
`PASTE YOUR LINK HERE`

Example:

```bash
docker pull your-username/movie-recommender
docker run -p 8000:8000 your-username/movie-recommender
```

---

## 📡 API Endpoints

* `/content?movie=batman`
* `/collaborative?movie=batman`
* `/hybrid?movie=batman`

---

## 💡 What I learned from this project

* How recommendation systems actually work under the hood
* Difference between content-based and collaborative filtering
* How to convert ML code into a usable API
* Basics of Docker and deployment
* Structuring a project like a real application

---

## 🔮 Possible improvements

* Add movie posters (using external API)
* Add user login + personalization
* Add evaluation metrics (precision@k, recall@k)
* Deploy fully on AWS with CI/CD

---

## 👤 Author

Mukul Mehta

---

If you found this useful, feel free to star ⭐ the repo.
