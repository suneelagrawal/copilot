import pandas as pd
import numpy as np

df = pd.read_csv('c:\my_python\panda\mall_customers.csv', index_col=0)
df.columns=["Gender","Age","Income","Spending"]

print(df.loc[:,"Age":"Spending"].mean())
#print(df.loc[:,["Age","Spending"]].mean())
#print(df["Age"].mean())
gp = df.groupby("Gender")
print(gp.mean())
print(gp.min())
print(gp.max())
print()
print(gp.mean().loc["Female","Age"])
