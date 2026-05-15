import streamlit as st
import pickle
import pandas as pd

books = pickle.load(open('books.pkl', 'rb'))
similarity = pickle.load(open('similarity_books.pkl', 'rb'))


full_data = pd.read_csv('books .csv')   
full_data['thumbnail'] = full_data['thumbnail'].fillna('')
full_data['thumbnail'] = full_data['thumbnail'].astype(str)
full_data['title'] = full_data['title'].str.lower()


st.title(" Book Recommendation System")

book_list = books['title'].values
selected_book = st.selectbox(
    "Select a book",
    book_list
)

def recommend(book_title):
    book_title = book_title.lower()
    
    matches = books[books['title'] == book_title]
    
    if matches.empty:
        return [], []
    
    index = matches.index[0]
    distances = similarity[index]
    
    book_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]
    
    recommended_books = []
    recommended_images = []
    
    for i in book_list:
        title = books.iloc[i[0]].title
        
        img_row = full_data[full_data['title'] == title]
        
        if not img_row.empty:
            img_url = img_row.iloc[0]['thumbnail']
            
            
            if isinstance(img_url, str) and img_url.startswith('http'):
                recommended_images.append(img_url)
            else:
                recommended_images.append(None)
        else:
            recommended_images.append(None)
        
        recommended_books.append(title)
    
    return recommended_books, recommended_images

    book_title = book_title.lower()
    
    matches = books[books['title'] == book_title]
    
    if matches.empty:
        return [], []
    
    index = matches.index[0]
    distances = similarity[index]
    
    book_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]
    
    recommended_books = []
    recommended_images = []
    
    for i in book_list:
        title = books.iloc[i[0]].title
        
        img_row = full_data[full_data['title'] == title]
        
        if not img_row.empty:
            img_url = img_row.iloc[0]['thumbnail']
        else:
            img_url = ""
        
        recommended_books.append(title)
        recommended_images.append(img_url)
    
    return recommended_books, recommended_images

if st.button("Recommend"):
    names, images = recommend(selected_book)
    
    cols = st.columns(5)

    for i in range(len(names)):
        with cols[i]:
            st.markdown(f"**{names[i].title()}**")
        
            if images[i]:
                st.image(images[i])
            else:
                st.write(" No Image Available")