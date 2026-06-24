import pandas as pd
 
print(pd.Series([100,200], index=['player1','player2'],))

df = pd.DataFrame({
    'player':['player1','player2'],
    'score':[100,200]

})
print(df)


print(df.loc[0])

#data = pd.read_csv('leaderboard.csv')
print(data.head())
print(data.dropna())
print(data.fillna(0))