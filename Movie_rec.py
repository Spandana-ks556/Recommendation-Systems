import streamlit as st
import pickle
import requests

# Load data
movies = pickle.load(open('movies_eve.pkl', 'rb'))
similarity = pickle.load(open('similarity_eve.pkl', 'rb'))


API_KEY = "e2efc52289860379765983cce93fb163"


def fetch_poster(movie_title):
    url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_title}"
    
    try:
        data = requests.get(url).json()
        
        if data['results']:
            poster_path = data['results'][0]['poster_path']
            
            if poster_path:
                return "https://image.tmdb.org/t/p/w500/" + poster_path
    except:
        pass
    
    return "https://via.placeholder.com/300x450?text=No+Image"



def recommend(movie_title):
    movie_title = movie_title.lower()
    
    matches = movies[movies['title'].str.lower() == movie_title]
    
    if matches.empty:
        return [], []
    
    index = matches.index[0]
    distances = similarity[index]
    
    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]
    
    names = []
    posters = []
    
    for i in movie_list:
        title = movies.iloc[i[0]].title
        
        names.append(title)
        posters.append(fetch_poster(title))
    
    return names, posters



st.title(" Movie Recommendation System")

selected_movie = st.selectbox(
    "Select a movie",
    movies['title'].values
)

if st.button("Recommend"):
    names, posters = recommend(selected_movie)
    
    cols = st.columns(5)
    
    for i in range(len(names)):
        with cols[i]:
            st.markdown(f"**{names[i]}**")
            st.image(posters[i], use_column_width=True)