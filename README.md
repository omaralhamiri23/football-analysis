# Football Analysis

Live app: https://omar23-football.streamlit.app

I play football, and I am the captain of my school team and of my football academy. I also follow football news, players and clubs every day. This project comes from my love for the game, and I want to keep improving it as much as I can.

This is a small project where I compare football players from ten leagues by their goals and matches. I am building it step by step with Python and pandas, and I write what I learn each day.

This is my third project, after Carbon-footprint-tracker (www.rectifygo.com) and my Columbia University summer Pre-College project.

My goal is to learn how to work with real data and to build a small app that shows how players compare.

I first built this project in a practice repo, and now I am rebuilding it here from the start, typing every line myself. I used an AI assistant for help when I got stuck.

I started this project on 5 November 2026 in Google Colab, with a practice account. On 2 December I started rebuilding it here, and the daily log below starts from that day. I will probably need more time to improve it.

I faced many difficulties in this project. I solved them by searching, collecting information and asking people who know more than me.

## Data

The player numbers are in the file players.csv (goals, matches and preferred foot for 130 players from ten leagues, season 2025/26, and 2025 for the MLS and Brazilian players because their seasons are in one year). I took the numbers from these websites: the MLS website (MLS), LaLiga Stats and TNT Sports (La Liga), TNT Sports and Transfermarkt (Premier League and Serie A), the Bundesliga website (Bundesliga), and Transfermarkt and TNT Sports (Ligue 1). For the new players, I took the numbers from Transfermarkt, Sofascore, FBref, MyFootballFacts, WorldFootball and TNT Sports. For the Emirati league I also used the official ADNOC Pro League website, and for the Brazilian league I used the Brazilian Football Confederation website. For the Emirati league I had fewer sources, so those numbers may be less exact. I checked them myself, but they may not be exact. Two players moved clubs during the season: Semenyo (Bournemouth to Man City) and Lepaul (Angers to Rennes). In the file I wrote their current club.
## Screenshots

![Top scorer view](screenshots/top-scorer.png)

![Compare two players view](screenshots/compare.png)

## How to run

To run the app on my computer, I use this command in the Terminal:

    python3 -m streamlit run app.py

The app opens in my browser on localhost:8501. It is only on my computer for now.

## What I learned

- In Python, I learned variables, lists, loops and if/else. I also learned dictionaries, and I used one to keep the color of each club.
- With pandas, I learned how to read a CSV file, choose only some players, sort them, and make a new column for goals per match.
- With Streamlit, I learned how to make a web page with menus, a table, a bar chart and colored boxes.
- I learned that football numbers are not always the same on every website, so I checked them myself and wrote my sources.
- I learned how to save my work on GitHub step by step, and how to write about it in my own words.
- With scikit-learn, I learned how to split players into training and test groups, and how to compare a model with a simple guess. I also learned that a better number does not always mean a better model.
- The hardest part for me was understanding each piece of code and then typing it myself in my own file. Sometimes I typed something wrong, so I tried again many times until it worked. I also asked people who know more than me, so I could learn and get better.
  
## Next ideas

- Show match results and upcoming matches, using a free football data website.
- Add a page with more player stats.
- Try the AI experiment again with more details about each player, like shots, minutes played and assists.
- Maybe put the app online later, when I am ready.
- Add more players who are not goalkeepers but scored very few goals, so the test is harder.
  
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

I also added a colored box for each player, with the color of his club, and I typed every line myself.

App: [app.py](app.py)

### Day 9 (8 December 2026)

Today I added the preferred foot of each player, and a menu in the sidebar to choose the foot. I also added 18 new players, so now the app has 26 players from six leagues.

I changed the name from Best player to Top scorer, and I typed every line myself.

App: [app.py](app.py)

### Day 10 (9 December 2026)

Today I changed the sidebar into a main menu called "What do you want to see?". Now I choose Top scorer, Players by foot, Players by position or Compare two players, and the options for my choice appear under it.
I also added a bar chart, and I typed every line myself.

App: [app.py](app.py)

### Day 11 (10 December 2026)

Today I added 24 new players, so now I have 50 players in total.
I added 4 new leagues: the Saudi, Emirati, Portuguese and Brazilian leagues.

I also added the colors of 22 new clubs.

I also colored the bars of the chart with the color of each club.

I collected the players data myself, and I typed every line myself.

App: [app.py](app.py)

### Day 12 (12 December 2026)

I added a new page called "Where to watch".

The page shows the official website link of the league you choose. I did not use any unofficial websites.

I tested all ten links myself and they all work.

I added another page called "League stats".

The page shows the total number of goals, the average number of goals per match, and the club that scored the most goals among my players.

I learned how to use groupby in pandas.

App: [app.py](app.py)

I installed the scikit-learn library to start learning about AI.

I did not change the app. 

Instead, I started learning and experimenting in a separate Python file called model.py.

The model tries to predict how many goals a player might score based on the number of matches they have played.

I split my 50 players into two groups: 40 players to train the model and 10 players to test it.

On the test players, the model was wrong by about 4.8 goals on average.

I also tried a very simple guess, the same average number of goals for every player. It was wrong by about 4.9 goals, which is almost the same.

I also tried adding two more things to the model: the player's position and foot. 

I hoped it would get better, but the mistake became 4.93 goals, so there was no real improvement.

I think the reason is that I have very little data (only 50 players, and only 10 in the test), and they are all top scorers, so the model does not see the full picture.

So I do not use the model in the app to make predictions. I will try again later with more players and different types of players.

Practice file: [model.py](model.py)

I added a new page to the app called "AI experiment".

The page shows a small table with the results of my experiment. The lower the number, the better.

The page does not predict the goals of any player. The model is not good enough yet, and the page says this clearly.

App: [app.py](app.py)

## Day 13 (15 December 2026)

I added 50 more players, 5 from each league.

Now I have 100 players, 10 from each league.

This time I tried to include different types of players, not only the top scorers.

I wrote the numbers by hand from screenshots of football stats websites.

Some of the new players scored only a few goals, like Pedri (2 goals) and Tadic (1 goal).

Then I ran model.py again with all 100 players.

This time 80 players trained the model and 20 players tested it.

The model with matches only was wrong by about 6.68 goals. The simple guess was wrong by about 7.33 goals, so the model is now a little better than the guess.

Adding position and foot helped the most this time. The mistake became 6.08 goals.

I cannot compare these numbers directly with the first try. The test players are different and the data is more varied, so the mistakes are bigger.

Also, 20 test players are still very few. A different split could give a different result, so this is not proof yet.

I updated the "AI experiment" page in the app to show both tries in one table. I still do not use the model to predict goals.

I also fixed a problem with the club colors. Clubs that are not in my color list now get a gray color, so the app does not crash.

App: [app.py](app.py)

Practice file: [model.py](model.py)

## Day 14 (16 December 2026)

Today I added 30 players who scored zero goals.

They are 20 goalkeepers and 10 defenders, two goalkeepers and one defender from each league.

Now I have 130 players, 13 from each of the 10 leagues.

Then I ran model.py again. This time 104 players trained the model and 26 players tested it.

The model with matches only was wrong by about 7.59 goals. The simple guess was wrong by about 8.07 goals.

Adding position and foot helped a lot. The mistake became 4.05 goals.

I think position helped so much because the 20 goalkeepers and 10 defenders all scored zero. This is an easy pattern to guess, so it does not mean the model can predict goals for forwards.

I cannot compare these numbers directly with the earlier tries, because the test players are different each time.

Also, 26 test players are still very few, so this is not proof.

I updated the "AI experiment" page in the app to show all three tries in one table. I still do not use the model to predict goals.

App: [app.py](app.py)

Practice file: [model.py](model.py)

## Day 15 (17 December 2026)

Today I worked on the design of the app. I wanted it to look more like the sports websites I follow.

I added a green banner at the top that shows the number of players and leagues.

I added three cards for the top three players. Each card uses the color of the player's club.

Some club colors were light, so the white text was hard to read. Now light colors get dark text and dark colors get white text.

I also added a "Menu" title to the sidebar and took new screenshots.

I made the background a little darker green.

I also added a new page called "Match results". It shows the last 10 finished matches of 12 competitions, like the Premier League and La Liga. The data comes from football-data.org. It is not my own data.

The free plan does not have every league. MLS and the Saudi league are not in it, so this page has different competitions from my players file.

The page needs a free key from football-data.org. I keep the key in a private file on my computer, and it is not on GitHub. Without a key, this page shows a message and the rest of the app still works.

I only took ideas for the colors and the layout. I did not copy any content from those websites.

In the evening I published the app online with Streamlit Community Cloud, so anyone can open it with the link at the top.
The API key is not in my code. I put it in a private place in the app settings.

App: [app.py](app.py)
