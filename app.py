import streamlit as st
from model import recommend
import random

st.set_page_config(
    page_title="CineFeed",
    page_icon="🎬",
    layout="centered"
)

# Session state for favorites
if "favorites" not in st.session_state:
    st.session_state.favorites = []

# CSS Styling
st.markdown("""
<style>

.stApp{
    background:#0f0f0f;
}

.header{
    text-align:center;
    color:white;
    font-size:48px;
    font-weight:bold;
    margin-bottom:0px;
}

.sub{
    text-align:center;
    color:#a0a0a0;
    margin-bottom:25px;
}

.movie-card{
    background:#1b1b1b;
    padding:18px;
    border-radius:18px;
    margin-top:15px;
    border:1px solid #333;
}

.poster{
    font-size:70px;
    text-align:center;
}

.footer{
    text-align:center;
    color:gray;
    margin-top:40px;
}

div[data-testid="stTextInput"] input{
    background:#1e1e1e;
    color:white;
    border-radius:15px;
    padding:12px;
}

.stButton button{
    width:100%;
    border-radius:15px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# Logo/Profile Area
st.markdown(
"""
<div class="header">🎬 CineFeed</div>
<div class="sub">
Your Personal Movie Discovery Feed
</div>
""",
unsafe_allow_html=True
)

# Trending Section
st.subheader("🔥 Trending Movies")

trending = [
    "Interstellar",
    "Avengers",
    "Batman",
    "Toy Story",
    "Inception"
]

cols = st.columns(5)

for i, movie in enumerate(trending):

    cols[i].markdown(
        f"""
        <div class='movie-card'>
        <div class='poster'>🍿</div>
        <center>{movie}</center>
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

movie = st.text_input(
    "",
    placeholder="Search Movie Example: Toy Story (1995)"
)

search = st.button("✨ Recommend Movies")

emoji_posters = [
    "🎥",
    "🍿",
    "🎬",
    "📽️",
    "⭐"
]

if search:

    if movie.strip():

        recommendations = recommend(movie)

        if recommendations:

            st.success(
                "Recommendations Ready!"
            )

            for rec in recommendations:

                poster = random.choice(
                    emoji_posters
                )

                st.markdown(
                    f"""
                    <div class='movie-card'>
                    <div class='poster'>{poster}</div>
                    <h3>{rec}</h3>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                c1, c2 = st.columns(2)

                with c1:

                    if st.button(
                        f"❤️ Like {rec}",
                        key=f"like_{rec}"
                    ):

                        st.success(
                            f"Liked {rec}"
                        )

                with c2:

                    if st.button(
                        f"⭐ Save {rec}",
                        key=f"save_{rec}"
                    ):

                        st.session_state.favorites.append(
                            rec
                        )

        else:

            st.error(
                "Movie not found"
            )

    else:

        st.warning(
            "Enter a movie name"
        )

# Favorites Section
st.divider()

st.subheader("⭐ Saved Favorites")

if st.session_state.favorites:

    for fav in set(
        st.session_state.favorites
    ):

        st.write(
            "•",
            fav
        )

else:

    st.write(
        "No favorites saved yet"
    )

st.markdown(
"""
<div class='footer'>
Built using Python • ML • Streamlit
</div>
""",
unsafe_allow_html=True
)