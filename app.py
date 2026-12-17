# Football Analysis app
import streamlit as st      # the library that makes the web page
import pandas as pd        # to read the players.csv file
import altair as alt   # a chart tool that lets us use our own colors exactly
import requests   # lets Python talk to websites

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
    "FC Dallas": "#BF0D3E",   # red
    "Chelsea": "#034694",   # blue
    "Napoli": "#12A0D7",   # light blue
    "Auxerre": "#003A8C",   # dark blue
    "Sporting CP": "#00A650",   # green
    "Benfica": "#E30613",   # red
    "Estoril Praia": "#003B7A",   # blue (their kit is yellow and blue, we use the dark one so    the white text is readable)
    "CD Nacional": "#1A1A1A",   # black
    "SC Braga": "#C8102E",   # red
    "Cruzeiro": "#0033A0",   # blue
    "Flamengo": "#B00020",   # red
    "Palmeiras": "#006437",   # green
    "Vasco da Gama": "#1A1A1A",   # black
    "Al Nassr": "#1B2A6B",   # dark blue (their kit is yellow, but white text is not readable on yellow)
    "Al Ahli": "#00704A",   # green
    "Al Qadsiah": "#1A1A1A",   # dark (check the logo)
    "Al Taawoun": "#D9531E",   # orange
    "Al Ain": "#6B2C91",   # purple
    "Al Wahda": "#7A1F2B",   # dark red (check the logo)
    "Shabab Al Ahli": "#C8102E",   # red
    "Al Dhafra": "#B8860B",   # dark gold (check the logo)
    "Khor Fakkan": "#1A1A1A",   # dark (check the logo)
}

sites = {   # the official website of each league
    "Premier League": "https://www.premierleague.com",
    "La Liga": "https://www.laliga.com",
    "Serie A": "https://www.legaseriea.it",
    "Bundesliga": "https://www.bundesliga.com",
    "Ligue 1": "https://www.ligue1.com",
    "MLS": "https://www.mlssoccer.com",
    "Saudi Pro League": "https://www.spl.com.sa",
    "ADNOC Pro League": "https://www.uaeproleague.ae",
    "Primeira Liga": "https://ligaportugal.pt",
    "Brasileirao Serie A": "https://www.cbf.com.br",
}
df = pd.read_csv("players.csv")   # the same file, now from this folder
st.markdown(f"<h2 style='background-color:#14532d; color:white; padding:14px; border-radius:8px; margin-bottom:16px'>{len(df)} players from {df['league'].nunique()} leagues</h2>", unsafe_allow_html=True)   # a green banner with the counts
# st.write(f"We have here {len(df)} players from {df['league'].nunique()} leagues")   # counts players and leagues from the file
df["rate"] = (df["goals"] / df["matches"]).round(2)   # goals per match
st.sidebar.header("Menu")   # a title at the top of the sidebar
league = st.sidebar.selectbox("League", df["league"].unique())   # a menu in the sidebar with the leagues
df = df[df["league"] == league]   # keep only the players of the chosen league
competitions = {   # the free competitions: the name we show -> the code the API uses
    "Premier League": "PL",
    "La Liga": "PD",
    "Bundesliga": "BL1",
    "Serie A": "SA",
    "Ligue 1": "FL1",
    "Championship": "ELC",
    "Eredivisie": "DED",
    "Primeira Liga": "PPL",
    "Brazilian Serie A": "BSA",
    "Champions League": "CL",
    "European Championship": "EC",
    "World Cup": "WC",
}

@st.cache_data(ttl=600)   # remember the answer for 10 minutes, so we do not call the API too often
def get_matches(code):   # ask the API for the finished matches of one competition
    key = st.secrets["football_data_key"]   # our private key, read from the secrets file
    url = f"https://api.football-data.org/v4/competitions/{code}/matches?status=FINISHED"   # the address of the data
    answer = requests.get(url, headers={"X-Auth-Token": key}, timeout=10)   # send the request with our key
    if answer.status_code != 200:   # 200 means everything went well
        return None   # no data, the page will show a message instead
    return answer.json()["matches"]   # the list of matches
view = st.sidebar.radio("What do you want to see?", ["Top scorer", "Players by foot", "Players by position", "Compare two players", "Where to watch", "League stats", "Match results", "AI experiment"])  # new choice at the end
if view == "Top scorer":   # the top scorer choices
    mode = st.sidebar.radio("Top scorer by", ["Goals per match", "Total goals"])   # two choices in the sidebar
    column = "rate" if mode == "Goals per match" else "goals"   # which column to sort by
elif view == "Players by foot":   # the foot choices (now we can add a third choice later)
    foot = st.sidebar.selectbox("Preferred foot", ["right", "left", "both"])   # which foot to show
    df = df[df["foot"] == foot]   # keep only the players with this foot
    column = "rate"   # sort by goals per match
elif view == "Players by position":   # the position choices
    position = st.sidebar.selectbox("Position", df["position"].unique())   # which position to show
    df = df[df["position"] == position]   # keep only the players in this position
    column = "rate"   # sort by goals per match
elif view == "Where to watch":   # the new page
    column = "rate"   # not used on this page, but the code below expects a column
elif view == "League stats":   # the stats page
    column = "rate"   # not used on this page, but the code below expects a column
elif view == "Match results":   # the match results page
    competition = st.sidebar.selectbox("Competition", list(competitions))   # choose one of the free competitions
    column = "rate"   # not used on this page, but the code below expects a column
elif view == "AI experiment":   # the new page
    column = "rate"   # same as the other pages, so the code below still works
else:   # the compare choices
    names = list(df["name"])   # the names of the players in this league
    first = st.sidebar.selectbox("First player", names)   # choose the first player
    second = st.sidebar.selectbox("Second player", names, index=1)   # choose the second player (starts on the second name)
    column = "rate"   # sort by goals per match


   
if df.empty:   # no players left after the filters
    st.warning("No players with this choice")   # a friendly message instead of an error
    st.stop()   # stop here, so the lines below do not run
if view == "Where to watch":   # the new page
    st.write(f"The official website of the {league}:")   # a short sentence with the league name
    st.markdown(f"[Open the website]({sites[league]})")   # a clickable link, taken from the sites dictionary
    st.stop()   # stop here, so the table and the charts are not shown
if view == "League stats":   # the stats page
    st.metric("Total goals", df["goals"].sum())   # all the goals of the players in this league
    st.metric("Average goals per match", round(df["rate"].mean(), 2))   # the average of the rate column
    by_club = df.groupby("club")["goals"].sum()   # groups the players by club and adds up their goals
    st.metric("Club with most goals (our players)", by_club.idxmax())   # the club with the highest total
    st.stop()   # stop here, so the table and the charts are not shown
if view == "Match results":   # the match results page
    st.subheader(f"Latest results: {competition}")   # a title with the competition name
    try:   # try to get the matches
        matches = get_matches(competitions[competition])   # the code of the chosen competition goes to the function
    except Exception:   # this happens, for example, if the secret key is missing
        st.warning("I could not read the API key, so I cannot load the results.")   # a friendly message
        st.stop()   # stop here
    if matches is None:   # the API did not send data
        st.warning("No results for this competition (it may not be in the free plan, or I sent too many requests).")   # a friendly message
        st.stop()   # stop here
    if len(matches) == 0:   # the competition exists, but no match is finished yet
        st.info("No finished matches yet.")   # a friendly message
        st.stop()   # stop here
    rows = []   # an empty list, we will add one row for each match
    for match in matches[-10:][::-1]:   # the last 10 matches, newest first
        score = match["score"]["fullTime"]   # the final score of the match
        rows.append({   # add one row for this match
            "Date": match["utcDate"][:10],   # only the date, without the time
            "Home": match["homeTeam"]["name"],   # the home team
            "Score": f"{score['home']} - {score['away']}",   # the final score
            "Away": match["awayTeam"]["name"],   # the away team
        })
    st.dataframe(pd.DataFrame(rows), hide_index=True)   # show the matches as a table
    st.caption("Data: football-data.org")   # say where the data comes from
    st.stop()   # stop here, so the big table is not shown
if view == "AI experiment": 
    results = pd.DataFrame({   # the numbers we got from model.py, written by hand
        "Model": ["Matches only", "Naive guess (same average for everyone)", "Matches + position + foot"],   # the three tries
        "50 players (mistake in goals)": [4.8, 4.9, 4.93],   # first try, from model.py
        "100 players (mistake in goals)": [6.68, 7.33, 6.08],   # second try, with more players
        "130 players (mistake in goals)": [7.59, 8.07, 4.05],   # third try, with goalkeepers and defenders
})
    st.dataframe(results)   # show the results as a small table  
    st.write("Each number is how many goals the model was wrong by, on average, on the test players (10 in the first try, 20 in the second, 26 in the third). Lower is better.")   # explains the table above
    st.warning("This is only a small experiment. In the third try, 30 of my 130 players scored zero goals, and 20 of them are goalkeepers. The model learned that position matters, but that is easy to guess. I tested on only 26 players, so I do not use the model to predict goals.")   # the honest limits of the experiment
    st.stop()   # do not show the table and chart below
if view == "Compare two players":   # show only the comparison in this view
    if first == second:   # the same player was chosen twice
        st.warning("Please choose two different players")   # a friendly message
        st.stop()   # stop here, so nothing else is shown
    two = df[df["name"].isin([first, second])].copy()   # keep only the two chosen players (a separate copy, so we can add a column)
    st.dataframe(two)   # a small table with only these two players
    two["color"] = two["club"].map(colors).fillna("#888888")   # the club color of each of the two players
    chart = alt.Chart(two).mark_bar().encode(   # a bar chart from the small table
        x=alt.X("name", sort=None),   # the two player names
        y="rate",   # goals per match
        color=alt.Color("color", scale=None),   # use the club colors as they are
    )
    st.altair_chart(chart)   # show the chart on the page
    st.stop()   # stop here, so the big table, chart and boxes below do not run


if view == "Top scorer":   # show the card only in this view
    best = df.sort_values(column, ascending=False).iloc[0]   # the first row = the best player
    st.metric("Top scorer", best["name"], best[column])   # a card: label, name, number
    top3 = df.sort_values(column, ascending=False).head(3)   # the three best players
    cols = st.columns(3)   # three columns side by side
    for n in range(len(top3)):   # go through the three players
        player = top3.iloc[n]   # the player number n (0, 1, 2)
        color = colors.get(player["club"], "#888888")   # the club color, gray if the club is missing
        r = int(color[1:3], 16)   # the red part of the hex color, as a number
        g = int(color[3:5], 16)   # the green part
        b = int(color[5:7], 16)   # the blue part
        light = 0.299 * r + 0.587 * g + 0.114 * b   # how bright the color looks to the eye
        text = "black" if light > 150 else "white"   # dark text on light colors
        cols[n].markdown(f"<div style='background-color:{color}; color:{text}; padding:14px; border-radius:8px; text-align:center'>#{n + 1}<br><b>{player['name']}</b><br>{player['club']}<br>{player[column]}</div>", unsafe_allow_html=True)   # a colored card for this player

table = df.sort_values(column, ascending=False).reset_index(drop=True)   # sort, then renumber the rows from 0
table.index = table.index + 1   # start the numbers from 1
st.dataframe(table)   # best player first, numbered 1, 2, 3...
table["color"] = table["club"].map(colors).fillna("#888888")   # for each player, take the club color from the colors dictionary
chart = alt.Chart(table).mark_bar().encode(   # a bar chart made from our table
    x=alt.X("name", sort=None),   # player names, in the same order as the table
    y=column,   # the numbers we chose
    color=alt.Color("color", scale=None),   # use the colors from our column exactly as they are
)
st.altair_chart(chart)   # show the chart on the page
for i, player in table.iterrows():   # go through the players one by one
    color = colors.get(player["club"], "#888888")   # use gray if the club is not in the colors list
    r = int(color[1:3], 16)   # the red part of the hex color, as a number
    g = int(color[3:5], 16)   # the green part
    b = int(color[5:7], 16)   # the blue part
    light = 0.299 * r + 0.587 * g + 0.114 * b   # how bright the color looks to the eye
    text = "black" if light > 150 else "white"   # dark text on light colors
    st.markdown(f"<h4 style='background-color:{color}; padding:8px; border-radius:8px; color:{text}; text-align:center'>{player['name']} - {player['club']}</h4>", unsafe_allow_html=True)   # a colored box for this player