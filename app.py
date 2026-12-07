# Football Analysis app
import streamlit as st      # the library that makes the web page
import pandas as pd        # to read the players.csv file

st.title("Football Analysis")   # the big title of the page


df = pd.read_csv("players.csv")   # the same file, now from this folder
df["rate"] = (df["goals"] / df["matches"]).round(2)   # goals per match
best = df.sort_values("rate", ascending=False).iloc[0]   # the first row = the best player
st.metric("Best player", best["name"], best["rate"])      # a card: label, name, rate
st.dataframe(df.sort_values("rate", ascending=False))   # best player first