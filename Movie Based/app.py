import streamlit as st
import pickle
import pandas as pd
import numpy as np

st.title('Movie Recommender System')
movies_list = pickle.load(open('movies_dict.pkl', 'rb'))
movies_list = pd.DataFrame(movies_list) 
similarity = pickle.load(open('similarity.pkl', 'rb'))
# movies_list = movies_list[['title', 'index']]
movies_list = movies_list['title']
print(movies_list[movies_list == 'Avatar'].index[0])
def recommend(movie):
    index = movies_list[movies_list == movie].index[0]
   
    distances = similarity[index]
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    recommended_movies = []
    for i in movie_list:
        #Poster fetching from Api
        movie_id = i[0]
        recommended_movies.append(movies_list[i[0]])
    st.write('Recommended Movies:')
    for i in recommended_movies:
        st.write(i)


option = st.selectbox('Select a movie', movies_list)
if st.button('Recommend'):
    recommend(option)