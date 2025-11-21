import streamlit as st
import pandas as pd
import pickle

# ----------------------------
# Load Model and Data
# ----------------------------
st.set_page_config(page_title="Movie Recommender", page_icon="🎬", layout="wide")

# Load preprocessed movies list + similarity matrix
@st.cache_resource
def load_data():
    movies = pickle.load(open("movies.pkl", "rb"))
    similarity = pickle.load(open("similarity.pkl", "rb"))
    return movies, similarity

movies, similarity = load_data()

# Get movie titles
movie_list = movies['title'].values

# -----------------------------------
# Recommend Function
# -----------------------------------
def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]
    distances = similarity[movie_index]
    recommended_movie_indices = sorted(
        list(enumerate(distances)), reverse=True, key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    for i in recommended_movie_indices:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies


# ----------------------------
# UI Design
# ----------------------------
st.title("🎬 Movie Recommender System")
st.write("Select any movie and get similar movie recommendations instantly!")

# Dropdown
selected_movie_name = st.selectbox("Choose a movie", movie_list)

# Recommend Button
if st.button("Recommend Movies 🎥"):
    recommendations = recommend(selected_movie_name)
    st.subheader("Recommended Movies:")
    for movie in recommendations:
        st.write("👉", movie)
