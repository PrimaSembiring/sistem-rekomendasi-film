# -*- coding: utf-8 -*-
import pickle
import streamlit as st
import requests
import numpy as np  

# ambil poster film
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    data = requests.get(url).json()
    poster_path = data.get('poster_path')
    if poster_path:
        return "http://image.tmdb.org/t/p/w500/" + poster_path
    else:
        # Kalau gak ada poster, tampilkan placeholder
        return "https://via.placeholder.com/500x750?text=No+Image"

# 🔹rekomendasi film
def rekomendasi(movie):
    # Cari index film
    index = df_data[df_data['title'] == movie].index[0]
    # Urutkan berdasarkan similarity
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    
    recommended_movies_name = []
    recommended_movies_poster = []
    
    for i in distances[1:6]:  # Ambil 5 film teratas
        movie_id = df_data.iloc[i[0]].movie_id
        recommended_movies_poster.append(fetch_poster(movie_id))
        recommended_movies_name.append(df_data.iloc[i[0]].title)
    
    return recommended_movies_name, recommended_movies_poster


# Judul utama Streamlit
st.header("Movie Recommendation Using Machine Learning")

#Load file model
df_data = pickle.load(open('model/movie_list.pkl', 'rb'))
similarity = pickle.load(open('model/similarity.pkl', 'rb'))

#Penting! Ubah similarity ke numpy array (penyebab error utama)
similarity = np.array(similarity)

df_data = df_data.reset_index(drop=True)

# Dropdown pilih film
movie_list = df_data['title'].values
selected_movie = st.selectbox(
    'Type or select a movie to get recommendation',
    movie_list
)

# Tombol rekomendasi
if st.button('Show recommendation', key='show_reco'):
    recommended_movies_name, recommended_movies_poster = rekomendasi(selected_movie)
    
    # Menampilkan hasil dalam 5 kolom
    cols = st.columns(5)
    for col, name, poster in zip(cols, recommended_movies_name, recommended_movies_poster):
        with col:
            st.text(name)
            st.image(poster)
