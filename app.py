# Football Analysis app
import streamlit as st      # the library that makes the web page
import pandas as pd        # to read the players.csv file

st.title("Football Analysis")   # the big title of the page
colors = {   # the color of each club
    "Inter Miami": "#F7B5CD",
    "Barcelona": "#A50044",
    "Real Madrid": "#FFFFFF",
    "Man City": "#6CABDD",
    "Bayern Munich": "#DC052D",
    "Inter": "#0068A8",
    "PSG": "#004170",
}


df = pd.read_csv("players.csv")   # the same file, now from this folder
df["rate"] = (df["goals"] / df["matches"]).round(2)   # goals per match
league = st.sidebar.selectbox("League", df["league"].unique())   # a menu in the sidebar with the leagues
df = df[df["league"] == league]   # keep only the players of the chosen league
mode = st.sidebar.radio("Best player by", ["Goals per match", "Total goals"])   # two choices in the sidebar
column = "rate" if mode == "Goals per match" else "goals"   # which column to sort by
best = df.sort_values(column, ascending=False).iloc[0]   # the first row = the best player
st.metric("Best player", best["name"], best[column])   # a card: label, name, number

st.dataframe(df.sort_values(column, ascending=False))   # best player first
for i, player in df.iterrows():   # go through the players one by one
    color = colors[player["club"]]   # the color of this player's club
    text = "black" if color == "#FFFFFF" else "white"   # dark text on a white box
    st.markdown(f"<h4 style='background-color:{color}; padding:8px; border-radius:8px; color:{text}; text-align:center'>{player['name']} - {player['club']}</h4>", unsafe_allow_html=True)   # a colored box for this player