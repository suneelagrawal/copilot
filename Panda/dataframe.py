import pandas as pd
import os

print(os.getcwd())

df = pd.read_csv('c:\my_python\panda\exercises.csv', sep=',', index_col=0)

#df.columns = ['Pullups1', 'Pushups2', 'Squats3']
#print(df.head(2))
#print(df.columns)

df.columns = df.columns.str.strip()
#print(df)
#print(df.at['Tue','Pullups'])
#df.at['Wed','Squats'] = 5
#print(df)
#print("Mon Squats",df.iat[0,2])
print(df.loc["Mon":"Sun":2])
print(df.loc[["Mon","Fri"],"Pushups":"Squats"])
print(df.loc[:,"Pushups":"Squats"])
print(df.iloc[:,1:2]) # does not include column with index 2 in this case
