import streamlit as st

st.set_page_config(
    page_title="Methodology - Hybrid Movie Recommender",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Recommendation Methodology")

st.markdown("""
### Overview
This hybrid movie recommendation system uses a similarity-based approach to provide personalized movie recommendations. 
The system analyzes movie characteristics and user preferences to suggest films that match your taste.
""")

st.markdown("---")

st.header("🔍 How It Works")

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Similarity Matrix")
    st.markdown("""
    - The system uses a **pre-computed similarity matrix** that calculates how similar each movie is to every other movie in the database
    - Similarity scores are computed based on various movie features such as:
      - **Genre** combinations
      - **Cast & Crew** information
      - **Plot** characteristics
      - **User ratings** patterns
    - Higher similarity scores indicate more similar movies
    """)

with col2:
    st.subheader("2. Recommendation Process")
    st.markdown("""
    - When you enter a movie title, the system:
      1. **Identifies** your input movie in the database
      2. **Retrieves** similarity scores for all other movies
      3. **Ranks** movies by similarity (excluding the input movie)
      4. **Returns** the top 10 most similar movies
    - Movies are ranked using cosine similarity or other distance metrics
    """)

st.markdown("---")

st.header("🎯 Hybrid Approach")

st.markdown("""
The "Hybrid" approach combines multiple recommendation strategies:

1. **Content-Based Filtering**
   - Analyzes movie attributes (genre, director, actors, plot)
   - Recommends movies with similar characteristics
   - Does not require user history

2. **Collaborative Filtering Elements**
   - Utilizes rating patterns from the dataset
   - Considers how users with similar tastes rate movies
   - Learns from collective user behavior

3. **Similarity-Based Matching**
   - Uses machine learning to compute multi-dimensional similarity
   - Accounts for nuanced relationships between movies
   - Provides more accurate recommendations than simple genre matching
""")

st.markdown("---")

st.header("📈 Technical Details")

st.subheader("Data Sources")
st.markdown("""
- **Movie Metadata**: Comprehensive movie database with titles, genres, cast, crew, and ratings
- **TMDB API**: Used to fetch movie posters and additional metadata
- **Pre-computed Similarity Matrix**: Calculated offline for fast recommendations
""")

st.subheader("Algorithm")
st.markdown("""
The similarity matrix is computed using techniques such as:

- **Vector Space Models**: Movies are represented as feature vectors
- **Cosine Similarity**: Measures the cosine of the angle between vectors
- **TF-IDF or Count Vectorization**: For text-based features (genres, descriptions)
- **Feature Engineering**: Combining multiple movie attributes into a unified representation
""")

st.markdown("---")

st.header("✨ Advantages")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    **🚀 Fast Recommendations**
    - Pre-computed similarity matrix enables instant results
    - No need for real-time computation
    """)

with col2:
    st.markdown("""
    **🎯 Accurate Suggestions**
    - Hybrid approach combines multiple signals
    - More nuanced than single-method approaches
    """)

with col3:
    st.markdown("""
    **📚 No User History Required**
    - Works immediately for new users
    - Content-based features provide baseline recommendations
    """)

st.markdown("---")

st.info("💡 **Note**: The similarity matrix is periodically updated to reflect new movies and changing user preferences. This ensures recommendations remain relevant and accurate over time.")