# Movie_Recommendation_System

A **Content-Based Movie Recommendation System** built with Python and Streamlit. This system recommends movies similar to a selected movie using metadata like genres, keywords, cast, and crew.

---

## Features

- **Content-Based Recommendations** using movie metadata.
- **Fetch Movie Posters** via TMDb API.
- **Interactive Web Interface** using Streamlit.
- **Top 10 Recommendations** displayed in a 2x5 grid.
- **Case-Insensitive Movie Search.**

---

## Dataset

The project uses the **TMDb Movie Metadata Dataset**:

- Includes movies, genres, keywords, cast, crew, and overview.
- Preprocessing:
  - Extract relevant features (`genres`, `keywords`, top 3 `cast`, `crew` director).
  - Combine features into a single `tags` column.
  - Convert all text to lowercase and clean unnecessary characters.

**Dataset source:** [TMDb Movie Metadata](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)

---

## How It Works

1. **Data Preprocessing**
   - Combine features into `tags`.
   - Vectorize `tags` using **TF-IDF**.

2. **Similarity Calculation**
   - Use **cosine similarity** to find similar movies.

3. **Recommendation**
   - User selects a movie.
   - Returns top 10 similar movies along with their posters.

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/sumankarkii897/Movie_Recommendation_System.git
cd Movie_Recommendation_System
