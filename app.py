
import streamlit as st
import pandas as pd

# Set up the PixelPick website
st.set_page_config(
    page_title="PixelPick",
    page_icon="🎮",
    layout="wide"
)

# Load the Steam games dataset
@st.cache_data
def load_games():
    return pd.read_csv("steam_games.csv")

games = load_games()

# Question 1: Find highly rated games within a budget
def budget_games(games, budget):
    affordable = games[games["price"] <= budget].copy()
    best = affordable.sort_values(
        "pct_pos_total", ascending=False
    )
    return best[
        ["name", "price", "pct_pos_total"]
    ].head(5)

# Question 2: Find the most gameplay hours per dollar
def best_value_games(games):
    paid = games[games["price"] > 0].copy()
    paid["hours_per_dollar"] = (
        paid["avg_playtime_hours"] / paid["price"]
    )
    best = paid.sort_values(
        "hours_per_dollar", ascending=False
    )
    return best[
        ["name", "price", "avg_playtime_hours", "hours_per_dollar"]
    ].head(5)

# Question 3: Find the best overall affordable games
def best_overall_games(games, budget):
    affordable = games[
        (games["price"] <= budget) &
        (games["avg_playtime_hours"] > 0)
    ].copy()

    best = affordable.sort_values(
        ["pct_pos_total", "avg_playtime_hours"],
        ascending=[False, False]
    )

    return best[
        ["name", "price", "pct_pos_total", "avg_playtime_hours"]
    ].head(5)

# Question 4: Compare free games and paid games
def compare_free_paid(games):
    comparison = games.copy()

    comparison["game_type"] = comparison["price"].apply(
        lambda price: "Free" if price == 0 else "Paid"
    )

    return comparison.groupby("game_type")[
        ["pct_pos_total", "avg_playtime_hours"]
    ].mean().round(1)

# Question 5: Find games with the biggest discounts
def best_discounted_games(games):
    discounted = games[games["discount"] > 0].copy()

    best = discounted.sort_values(
        ["discount", "pct_pos_total"],
        ascending=[False, False]
    )

    return best[
        ["name", "price", "discount", "pct_pos_total"]
    ].head(5)

# PixelPick class for game recommendations
class PixelPickApp:
    def __init__(self, games):
        self.games = games

    def recommend(self, budget):
        return best_overall_games(self.games, budget)

app = PixelPickApp(games)

# Website title and introduction
st.title("🎮 PixelPick")
st.write(
    "Find the best Steam games for your money by comparing "
    "game prices, player ratings, and average playtime."
)

st.info(
    "PixelPick analyzes 1,000 Steam games to help gaming "
    "stores recommend games to customers."
)

# Dashboard information
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Games Analyzed", len(games))

with col2:
    st.metric("Business Questions", 5)

with col3:
    st.metric("Average Positive Rating",
              f"{games['pct_pos_total'].mean():.1f}%")

st.divider()

# Let the user choose a budget
st.subheader("💰 Choose Your Budget")

budget = st.slider(
    "Maximum game price ($)",
    min_value=0,
    max_value=100,
    value=20,
    step=5
)

st.write(f"Showing results for a budget of **${budget}**")

st.divider()

# Create five tabs for the five sub-questions
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "💵 Budget",
    "⏱️ Best Value",
    "🏆 Best Overall",
    "🆓 Free vs Paid",
    "🏷️ Discounts"
])

# TAB 1: Budget recommendations
with tab1:
    st.header("Which highly rated games fit your budget?")

    st.write(
        "This section finds games within your budget "
        "and sorts them by positive player reviews."
    )

    results = budget_games(games, budget)

    st.subheader("Top 5 Affordable Games")
    st.dataframe(results, hide_index=True)

    if not results.empty:
        st.subheader("Positive Review Ratings")

        st.bar_chart(
            results.set_index("name")["pct_pos_total"]
        )

        st.caption(
            "Higher percentages mean more positive reviews."
        )
    else:
        st.warning("No games found within this budget.")

# TAB 2: Best gameplay value
with tab2:
    st.header("Which games offer the most gameplay per dollar?")

    st.write(
        "This section divides average playtime by price "
        "to find games offering the most gameplay value."
    )

    results = best_value_games(games)

    st.subheader("Top 5 Games by Hours per Dollar")
    st.dataframe(results, hide_index=True)

    st.subheader("Gameplay Hours per Dollar")

    st.bar_chart(
        results.set_index("name")["hours_per_dollar"]
    )

    st.caption(
        "For example, 50 hours per dollar means an average "
        "of 50 recorded playtime hours for each dollar."
    )

# TAB 3: Best overall recommendations
with tab3:
    st.header("Which games offer the best overall value?")

    st.write(
        "This section recommends highly rated games "
        "within your budget that have recorded playtime."
    )

    results = app.recommend(budget)

    st.subheader("Top 5 Overall Recommendations")
    st.dataframe(results, hide_index=True)

    if not results.empty:
        left, right = st.columns(2)

        with left:
            st.subheader("Average Playtime")
            st.bar_chart(
                results.set_index("name")["avg_playtime_hours"]
            )

        with right:
            st.subheader("Game Prices")
            st.bar_chart(
                results.set_index("name")["price"]
            )

        st.caption(
            "Games are ranked by positive review percentage, "
            "with playtime used to break ties."
        )
    else:
        st.warning(
            "No games with recorded playtime were found."
        )

# TAB 4: Free games versus paid games
with tab4:
    st.header("Are free games or paid games rated better?")

    st.write(
        "This section compares average player ratings "
        "and average playtime for free and paid games."
    )

    results = compare_free_paid(games)

    st.subheader("Free vs Paid Comparison")
    st.dataframe(results)

    left, right = st.columns(2)

    with left:
        st.subheader("Average Positive Ratings")
        st.bar_chart(results["pct_pos_total"])

    with right:
        st.subheader("Average Playtime")
        st.bar_chart(results["avg_playtime_hours"])

    free_rating = results.loc["Free", "pct_pos_total"]
    paid_rating = results.loc["Paid", "pct_pos_total"]

    if paid_rating > free_rating:
        st.success(
            "In this dataset, paid games have higher "
            "average positive ratings than free games."
        )
    elif free_rating > paid_rating:
        st.success(
            "In this dataset, free games have higher "
            "average positive ratings than paid games."
        )
    else:
        st.info(
            "Free and paid games have the same average rating."
        )

# TAB 5: Biggest recorded discounts
with tab5:
    st.header("Which discounted games are worth considering?")

    st.write(
        "This section finds the games with the biggest "
        "recorded discounts and compares their ratings."
    )

    results = best_discounted_games(games)

    if not results.empty:
        st.subheader("Top 5 Discounted Games")
        st.dataframe(results, hide_index=True)

        st.subheader("Discount Percentages")
        st.bar_chart(
            results.set_index("name")["discount"]
        )

        st.subheader("Positive Review Ratings")
        st.bar_chart(
            results.set_index("name")["pct_pos_total"]
        )

        st.caption(
            "Discounts are from the historical dataset "
            "and may not match current Steam prices."
        )
    else:
        st.warning(
            "No discounted games were found in the dataset."
        )

# Footer
st.divider()
st.caption(
    "PixelPick | MIST 4600 | University of Georgia"
)
st.caption(
    "Dataset: 1,000 Steam games, March 2025. "
    "Prices, discounts, and playtime are historical values."
)
