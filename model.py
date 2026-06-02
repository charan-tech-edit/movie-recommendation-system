import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Load datasets
movies = pd.read_csv("data/movies.csv")
ratings = pd.read_csv("data/ratings.csv")

# Merge datasets
data = movies.merge(
    ratings,
    on="movieId"
)

# Create user-movie matrix
movie_matrix = data.pivot_table(
    index="userId",
    columns="title",
    values="rating"
)

# Replace missing values
movie_matrix = movie_matrix.fillna(0)

# Create similarity matrix
similarity = cosine_similarity(
    movie_matrix.T
)

# Store movie names
movie_names = movie_matrix.columns


def recommend(movie):

    if movie not in movie_names:
        return None

    idx = movie_names.get_loc(movie)

    scores = list(
        enumerate(similarity[idx])
    )

    scores = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )

    recommendations = scores[1:6]

    recommended_movies = []

    for movie_index, score in recommendations:

        recommended_movies.append(
            movie_names[movie_index]
        )

    return recommended_movies