import streamlit as st
import requests

API_URL = "http://api:8000"

st.title("🎬 Movie Recommender System")

movie = st.text_input("Enter movie name")

option = st.selectbox(
    "Choose Recommendation Type",
    ["Content-Based", "Collaborative", "Hybrid"]
)

if st.button("Recommend"):
    if option == "Content-Based":
        res = requests.get(f"{API_URL}/content", params={"movie": movie})
    elif option == "Collaborative":
        res = requests.get(f"{API_URL}/collaborative", params={"movie": movie})
    else:
        res = requests.get(f"{API_URL}/hybrid", params={"movie": movie})

    st.write(res.json())