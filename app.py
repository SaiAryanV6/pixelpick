
import streamlit as st
import pandas as pd

# Set up the PixelPick website
st.set_page_config(page_title="PixelPick", page_icon="🎮", layout="wide")

# Load the Steam games dataset
@st.cache_data
def load_games():
    return pd.read_csv("steam_games.csv")

games = load_games()

# Question 1: Find highly rated games within a budget
def budget_games(games, budget):
    affordable = games[games["price"] <= budget]
    best = affordable.sort_values("pct_pos_total", ascending=False)
    return best[["name", "price", "pct_pos_total"]].head(5)

# Question 2: Find games with the most playtime per dollar
def best_value_games(games):
    paid = games[games["price"] > 0].copy()
    paid["hours_per_dollar"] = paid["avg_playtime_hours"] / paid["price"]
    best = paid.sort_values("hours_per_dollar", ascending=False)
    return best[["name", "price", "avg_playtime_hours", "hours_per_dollar"]].head(5)

# Question 3: Find the best affordable games
def best_overall_games(games, budget):
    affordable = games[
        (games["price"] <= budget) &
        (games["avg_playtime_hours"] > 0)
    ].copy()
    best = affordable.sort_values(
        ["pct_pos_total", "avg_playtime_hours"],
        ascending=[False, False]
    )
    return best[["name", "price", "pct_pos_total", "avg_playtime_hours"]].head(5)

# Question 4: Compare free and paid games
def compare_free_paid(games):
    comparison = games.copy()
    comparison["game_type"] = comparison["price"].apply(
        lambda price: "Free" if price == 0 else "Paid"
    )
    return comparison.groupby("game_type")[
        ["pct_pos_total", "avg_playtime_hours"]
    ].mean().round(1)

# PixelPick class
class PixelPickApp:
    def __init__(self, games):
        self.games = games

    def recommend(self, budget):
        return best_overall_games(self.games, budget)

app = PixelPickApp(games)

# Website title
st.title("🎮 PixelPick")
st.write("Find highly rated Steam games that fit your budget!")

# Budget slider
budget = st.slider("Choose your budget ($)", 0, 100, 20, 5)

# Display recommendations
st.subheader("Recommended Games")
recommendations = app.recommend(budget)
st.dataframe(recommendations, hide_index=True)

# Show a chart comparing playtime
if not recommendations.empty:
    st.subheader("Average Playtime")
    st.bar_chart(recommendations.set_index("name")["avg_playtime_hours"])

# Additional analyses
tab1, tab2, tab3 = st.tabs(["Best Value", "Top Rated", "Free vs Paid"])

with tab1:
    st.write("Games with the most hours of gameplay per dollar")
    st.dataframe(best_value_games(games), hide_index=True)

with tab2:
    st.write("Highest rated games within your budget")
    st.dataframe(budget_games(games, budget), hide_index=True)

with tab3:
    st.write("Average ratings and playtime for free vs paid games")
    st.dataframe(compare_free_paid(games))

st.caption("PixelPick | MIST 4600 | Steam Games Dataset")
