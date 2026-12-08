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
    "LAFC": "#C39E6D",
    "Nashville SC": "#1F1646",
    "San Diego FC": "#3A6EA5",
    "Mallorca": "#E20613",
    "Osasuna": "#A6192E",
    "Brentford": "#D20000",
    "Aston Villa": "#670E36",
    "Dortmund": "#D4A800",
    "Stuttgart": "#E32219",
    "Bayer Leverkusen": "#1A1A1A",
    "AS Roma": "#8B1A2B",
    "Como": "#2A4D9B",
    "Marseille": "#2FAEE0",
    "Strasbourg": "#005BAC",
    "Rennes": "#C8102E",
}


df = pd.read_csv("players.csv")   # the same file, now from this folder
st.write(f"We have here {len(df)} players from the top {df['league'].nunique()} leagues")   # counts players and leagues from the file
df["rate"] = (df["goals"] / df["matches"]).round(2)   # goals per match
league = st.sidebar.selectbox("League", df["league"].unique())   # a menu in the sidebar with the leagues
df = df[df["league"] == league]   # keep only the players of the chosen league
foot = st.sidebar.selectbox("Preferred foot", ["all", "right", "left", "both"])   # a menu in the sidebar for the foot
if foot != "all":   # only filter when a specific foot is chosen
    df = df[df["foot"] == foot]   # keep only the players with this foot
if df.empty:   # no players left after the filters
    st.warning("No players with this choice")   # a friendly message instead of an error
    st.stop()   # stop here, so the lines below do not run
mode = st.sidebar.radio("Top scorer by", ["Goals per match", "Total goals"])   # two choices in the sidebar
column = "rate" if mode == "Goals per match" else "goals"   # which column to sort by
best = df.sort_values(column, ascending=False).iloc[0]   # the first row = the best player
label = "Top scorer" if foot == "all" else f"Top scorer ({foot} foot)"   # show the chosen foot in the card title
st.metric(label, best["name"], best[column])   # a card: label, name, number

table = df.sort_values(column, ascending=False).reset_index(drop=True)   # sort, then renumber the rows from 0
table.index = table.index + 1   # start the numbers from 1
st.dataframe(table)   # best player first, numbered 1, 2, 3...
for i, player in table.iterrows():   # go through the players one by one
    color = colors[player["club"]]   # the color of this player's club
    text = "black" if color == "#FFFFFF" else "white"   # dark text on a white box
    st.markdown(f"<h4 style='background-color:{color}; padding:8px; border-radius:8px; color:{text}; text-align:center'>{player['name']} - {player['club']}</h4>", unsafe_allow_html=True)   # a colored box for this player