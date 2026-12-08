# Football Analysis

I love football, and I am the captain of my school football team and of my football academy. That is why I decided to build this project.

This is a small project where I compare 8 football players by their goals and matches. I am building it step by step with Python and pandas, and I write what I learn each day.

This is my third project, after Carbon-footprint-tracker (www.rectifygo.com) and my Columbia University summer Pre-College project.

My goal is to learn how to work with real data and to build a small app that shows how players compare.

I first built this project in a practice repo, and now I am rebuilding it here from the start, typing every line myself. I used an AI assistant for help when I got stuck.

## Data

The player numbers are in the file players.csv (goals and matches for 8 players, season 2025/26, and 2025 for Messi because the MLS season is in one year). I took the numbers from football stats websites, so they may not be exact.

## Daily steps

### Day 1 (2 December 2026)

Today I started coding in Google Colab. I learned how to use print and variables to store a player's name, goals and matches.

I added all 8 players one by one, and I typed every line myself.

Notebook: [day1.ipynb](notebooks/day1.ipynb)

### Day 2 (3 December 2026)

Today I learned if / else. The program checks the goals per match and decides if a player is excellent or needs improvement.

I did it for all 8 players, one by one, and I typed every line myself. I also wrote comments to explain my code.

Notebook: [day2.ipynb](notebooks/day2.ipynb)

### Day 3 (4 December 2026)

Today I learned lists. I put the names of all 8 players in one list, and I made two more lists for their goals and matches.

I used the number of each player (it starts from 0) to get his name, goals and matches. I typed every line myself.

Notebook: [day3.ipynb](notebooks/day3.ipynb)

### Day 4 (5 December 2026)

Today I learned the for loop. It goes through the list of players one by one, so I wrote one cell instead of 8 cells like in day 1.

I also used enumerate to get the number of each player, and I typed every line myself.

Notebook: [day4.ipynb](notebooks/day4.ipynb)

### Day 5 (6 December 2026)

Today I put everything together: lists, the for loop and if / else. I calculated the goals per match of every player, and the program decided who is excellent and who needs improvement.

I also found the best player, which is Kane with 1.16 goals per match. I typed every line myself.

Notebook: [day5.ipynb](notebooks/day5.ipynb)

### Day 6 (7 December 2026)

Today I learned pandas. I read the players.csv file from this project, and the data came as a table with all 8 players.

I made a new column for goals per match, and I sorted the table to find the best player. Kane is the first with 1.16. I typed every line myself.

Notebook: [day6.ipynb](notebooks/day6.ipynb)

### Day 7 (7 December 2026)

Today I built my first web app with Streamlit. It shows the best player in a card and a table with all 8 players.

I also made the page green like a football pitch, and I typed every line myself.

App: [app.py](app.py)

### Day 8 (8 December 2026)

Today I added new things to my app. Now I can choose a league from the sidebar, and I can choose if the best player is by goals per match or by total goals.

I also added a box with the color of the club of the best player, and I typed every line myself.

App: [app.py](app.py)
