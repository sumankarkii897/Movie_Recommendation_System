import streamlit as st 
import pandas as pd
import requests
import pickle

# load model
with open("movie.pkl","rb") as file:
    movies,cosine_sim = pickle.load(file)

def get_recommendation(title,cosine_sim=cosine_sim):
    # find index case insensitively
    idx_list=movies[movies["title"].str.lower()== title.lower()].index
    if len(idx_list)==0:
        return f"Movie '{title}' not found"
    idx=idx_list[0]
    sim_scores=list(enumerate(cosine_sim[idx]))
    sim_scores=sorted(sim_scores,key=lambda x:x[1], reverse=True)
    sim_scores=sim_scores[1:11] # get top 10 similar movies
    movie_indices=[i[0] for i in sim_scores]
    return movies[["title","movie_id"]].iloc[movie_indices]


def fetch_poster(movie_id):
    api_key = "" # TMDB APi key
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}"
    response = requests.get(url)
    data = response.json()
    
    poster_path = data.get("poster_path")
    if poster_path is None:
        return "Poster not available"
    
    full_path = f"https://image.tmdb.org/t/p/w500{poster_path}"
    return full_path

st.title("Movie Recommendation System")
selected_movie=st.selectbox("Select a movie : ",movies["title"].values)

if st.button("Recommend"):
    recommendatations=get_recommendation(selected_movie)
    st.write("Top 10 recommended movies :")
    
    # Creating 2*5 grid layout
    for i in range(0,10,5): # for loop over rows (2 rows,5 movies each)
        cols=st.columns(5) # create 5 columns for each row
        for col,j in zip(cols,range(i,i+5)):
            if j < len(recommendatations):
                movie_title=recommendatations.iloc[j]["title"]
                movie_id=recommendatations.iloc[j]["movie_id"]
                poster_url=fetch_poster(movie_id)
                with col:
                    st.image(poster_url,width=150)
                    st.write(movie_title)