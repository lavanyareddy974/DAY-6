import streamlit as st
import random
import pandas as pd

# -------------------------------
# CONFIG
# -------------------------------
st.set_page_config(page_title="A/B Testing Dashboard", layout="wide")

# -------------------------------
# SESSION STATE INIT
# -------------------------------
if "user" not in st.session_state:
    st.session_state.user = None
if "variant" not in st.session_state:
    st.session_state.variant = None
if "clicks" not in st.session_state:
    st.session_state.clicks = {"A": 0, "B": 0, "C": 0}
if "views" not in st.session_state:
    st.session_state.views = {"A": 0, "B": 0, "C": 0}

# -------------------------------
# DATA
# -------------------------------
movies = [
    {"id": 1, "title": "Inception"},
    {"id": 2, "title": "Interstellar"},
    {"id": 3, "title": "Avengers"},
    {"id": 4, "title": "Titanic"},
]

# -------------------------------
# FUNCTIONS
# -------------------------------
def assign_variant():
    return random.choice(["A", "B", "C"])

def get_recommendations(variant):
    if variant == "A":
        return movies[:2]  # SVD
    elif variant == "B":
        return movies[1:3]  # Neural CF
    else:
        return movies  # Hybrid

def get_winner():
    max_score = 0
    winner = "A"
    for v in ["A", "B", "C"]:
        score = st.session_state.clicks[v] + st.session_state.views[v]
        if score > max_score:
            max_score = score
            winner = v
    return winner

# -------------------------------
# LOGIN
# -------------------------------
st.title("🎬 Movie Recommendation A/B Testing Dashboard")

if not st.session_state.user:
    if st.button("Login"):
        st.session_state.user = "User1"
        st.session_state.variant = assign_variant()
        st.success("Logged in successfully!")
else:
    st.subheader(f"Assigned Variant: {st.session_state.variant}")

    # -------------------------------
    # RECOMMENDATIONS
    # -------------------------------
    st.subheader("Recommended Movies")

    recs = get_recommendations(st.session_state.variant)

    for movie in recs:
        col1, col2, col3 = st.columns([3,1,1])

        with col1:
            st.write(movie["title"])

        with col2:
            if st.button(f"Click {movie['id']}"):
                st.session_state.clicks[st.session_state.variant] += 1

        with col3:
            if st.button(f"Watch {movie['id']}"):
                st.session_state.views[st.session_state.variant] += 1

    # -------------------------------
    # METRICS
    # -------------------------------
    st.subheader("📊 A/B Test Results")

    df = pd.DataFrame({
        "Variant": ["A", "B", "C"],
        "Clicks": [
            st.session_state.clicks["A"],
            st.session_state.clicks["B"],
            st.session_state.clicks["C"]
        ],
        "Views": [
            st.session_state.views["A"],
            st.session_state.views["B"],
            st.session_state.views["C"]
        ]
    })

    st.dataframe(df)

    # Bar Chart
    st.bar_chart(df.set_index("Variant"))

    # -------------------------------
    # WINNER
    # -------------------------------
    winner = get_winner()
    st.success(f"🏆 Winning Variant: {winner}")

    # -------------------------------
    # METRIC CALCULATIONS
    # -------------------------------
    st.subheader("📈 Metrics")

    for v in ["A", "B", "C"]:
        clicks = st.session_state.clicks[v]
        views = st.session_state.views[v]

        ctr = clicks if clicks == 0 else clicks / (clicks + 1)
        wtr = 0 if clicks == 0 else views / clicks

        st.write(f"Variant {v}: CTR={ctr:.2f}, WTR={wtr:.2f}")