HEAD
from tkinter.filedialog import Directory
from turtle import distance
import streamlit as st
import pickle
import numpy as np
import pandas as pd

## Streamlit is for Front end code
## Pickle id for deployment

## Load the pre-trained model for similarity recommendation system

try:
    movie_list = pickle.load(open('movies.pkl','rb'))
    similarity = pickle.load(open('similarity.pkl','rb'))
except FileNotFoundError:
    st.error("Model files not found. Please ensure 'movies.pkl' and 'similarity.pkl' are in the correct Directory.")
    st.stop()

movies = pd.DataFrame(movie_list)

def recommend(movie):
    movie_index = movies[movies['title']==movie].index[0]
    distances = similarity[movie_index]
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x:x[1])[1:6]


    recommended_movies = []
    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

st.title('Movie Recommender System')
selected_movie_name = st.selectbox(
    'Select a movie you like:', movies['title'].values
    )

if st.button('Show Recommendations:'):
    recommendations = recommend(selected_movie_name)
    st.subheader('Top 5 Recommended Movies:')
    for i, movie in enumerate(recommendations, start=1):
        st.write(f"{i}{movie}")
    


from tkinter.filedialog import Directory
from turtle import distance
import streamlit as st
import pickle
import numpy as np
import pandas as pd

## Streamlit is for Front end code
## Pickle id for deployment

## Load the pre-trained model for similarity recommendation system

try:
    movie_list = pickle.load(open('movies.pkl','rb'))
    similarity = pickle.load(open('similarity.pkl','rb'))
except FileNotFoundError:
    st.error("Model files not found. Please ensure 'movies.pkl' and 'similarity.pkl' are in the correct Directory.")
    st.stop()

movies = pd.DataFrame(movie_list)

def recommend(movie):
    movie_index = movies[movies['title']==movie].index[0]
    distances = similarity[movie_index]
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x:x[1])[1:6]


    recommended_movies = []
    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

st.title('Movie Recommender System')
selected_movie_name = st.selectbox(
    'Select a movie you like:', movies['title'].values
    )

if st.button('Show Recommendations:'):
    recommendations = recommend(selected_movie_name)
    st.subheader('Top 5 Recommended Movies:')
    for i, movie in enumerate(recommendations, start=1):
        st.write(f"{i}{movie}")
    


 b5ded3bb64775627f8fba54f7b2d9b53fb0bcb6e
