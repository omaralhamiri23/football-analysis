import pandas as pd   # the library that reads the CSV file

df = pd.read_csv("players.csv")   # the same players data of the app
print(df.head())   # shows the first 5 rows in the Terminal
X = df[["matches"]]   # the input: number of matches (double brackets keep it as a table)
y = df["goals"]   # the answer we want to predict: goals
print(X.shape, y.shape)   # shows (rows, columns) of each one
from sklearn.model_selection import train_test_split   # a tool that splits the data into two parts

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)   # 20% of the players are kept for the test
print(len(X_train), len(X_test))   # shows how many players are in each part
from sklearn.linear_model import LinearRegression   # the simple model: finds the best straight line

model = LinearRegression()   # creates an empty model (it knows nothing yet)
model.fit(X_train, y_train)   # the model learns from the 40 training players
print("Goals per match learned by the model:", round(model.coef_[0], 2))   # how many goals one extra match adds
from sklearn.metrics import mean_absolute_error   # a tool that measures the average mistake

predictions = model.predict(X_test)   # the model guesses the goals of the 10 test players
error = mean_absolute_error(y_test, predictions)   # compares the guesses with the real goals
print("Average mistake on the test players:", round(error, 2), "goals")   # the result
naive = [y_train.mean()] * len(y_test)   # a naive guess: the same average goals for every test player
naive_error = mean_absolute_error(y_test, naive)   # the mistake of the naive guess
print("Average mistake of the naive guess:", round(naive_error, 2), "goals")   # to compare with the model
X2 = pd.get_dummies(df[["matches", "position", "foot"]])   # turns the words (position, foot) into 0/1 columns
print(X2.columns.tolist())   # shows the names of the new columns
X2_train, X2_test = train_test_split(X2, test_size=0.2, random_state=42)   # the same split, so the same 10 test players
model2 = LinearRegression()   # a new empty model
model2.fit(X2_train, y_train)   # it learns from matches + position + foot
error2 = mean_absolute_error(y_test, model2.predict(X2_test))   # the mistake of the new model
print("Average mistake with position and foot:", round(error2, 2), "goals")   # to compare with 4.8 and 4.9