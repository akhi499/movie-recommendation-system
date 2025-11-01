import streamlit as st
import pickle
import pandas as pd
from recommendation import recommend_movies, filtered_movies

# Add custom CSS for hover effect and responsive scaling
st.markdown("""
<style>
/* Ensure proper viewport scaling */
html {
    font-size: 16px;
}

/* Responsive container */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 95%;
}

/* Reduce column spacing */
div[data-testid="column"] {
    padding: 0 8px;
}

.movie-tile {
    transition: transform 0.3s ease;
    position: relative;
    display: flex;
    flex-direction: column;
    align-items: center;
    width: 100%;
    margin-bottom: 20px;
}

.movie-tile:hover {
    transform: scale(1.03);
    z-index: 10;
}

.movie-tile img {
    width: 100%;
    max-width: 200px;
    height: auto;
    aspect-ratio: 2/3;
    object-fit: cover;
    display: block;
}

.movie-tile p {
    text-align: center;
    margin: 10px auto 0 auto;
    padding: 0;
    width: 100%;
    max-width: 200px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    font-size: clamp(13px, 1.3vw, 15px);
    cursor: default;
    position: relative;
}

/* Tooltip on hover */
.movie-tile p:hover::after {
    content: attr(data-title);
    position: absolute;
    bottom: 100%;
    left: 50%;
    transform: translateX(-50%);
    background-color: rgba(0, 0, 0, 0.9);
    color: white;
    padding: 8px 12px;
    border-radius: 6px;
    white-space: normal;
    width: max-content;
    max-width: 250px;
    font-size: 13px;
    z-index: 1000;
    margin-bottom: 8px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    pointer-events: none;
}

/* Tooltip arrow */
.movie-tile p:hover::before {
    content: '';
    position: absolute;
    bottom: 100%;
    left: 50%;
    transform: translateX(-50%);
    border: 6px solid transparent;
    border-top-color: rgba(0, 0, 0, 0.9);
    margin-bottom: 2px;
    z-index: 1001;
    pointer-events: none;
}

/* Responsive adjustments for smaller screens */
@media (max-width: 768px) {
    .main .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
    
    .movie-tile img {
        max-width: 140px;
    }
    
    .movie-tile p {
        max-width: 140px;
        font-size: 12px;
    }
}

/* Adjust column spacing on mobile */
@media (max-width: 480px) {
    div[data-testid="column"] {
        padding: 0 5px;
    }
    
    .movie-tile img {
        max-width: 120px;
    }
    
    .movie-tile p {
        max-width: 120px;
    }
}
</style>
""", unsafe_allow_html=True)

# Set page config for better responsive behavior
st.set_page_config(
    page_title="Hybrid Movie Recommender",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🎬 Hybrid Movie Recommender")
st.markdown("### Get personalized movie recommendations based on your preferences")

# Load filtered movies (with ratings)
filtered_movies = pd.read_pickle('filtered_movies.pkl')

movie_title = st.text_input("Enter a movie title for recommendations:")

if movie_title:
    # Search movie by title containing input (case insensitive)
    filtered = filtered_movies[filtered_movies['title'].str.contains(movie_title, case=False, na=False)]
    
    if filtered.empty:
        st.warning("Movie not found in database")
    else:
        movie_id = filtered.iloc[0]['id']
        recommendations = recommend_movies(movie_id, top_n=10)

        cols = st.columns(5)
        for idx, row in recommendations.iterrows():
            with cols[idx % 5]:
                # Wrap the movie tile in a div with the custom CSS class
                # Add data-title attribute for tooltip
                title_escaped = row['title'].replace('"', '&quot;')
                st.markdown(f"""
                    <div class="movie-tile">
                        <img src="{row['poster_url']}" alt="{row['title']}">
                        <p data-title="{title_escaped}">{row['title']}</p>
                    </div>
                """, unsafe_allow_html=True)