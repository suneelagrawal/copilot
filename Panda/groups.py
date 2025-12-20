import pandas as pd

df = pd.read_csv('c:\my_python\panda\mall_customers.csv', index_col=0)
df.columns=["Gender","Age","Income","Spending"]

#print(df.columns)
#print(df.head())
gp = df.groupby("Gender")
print("# Groups:",gp.ngroups)
print("Groups:",gp.groups)
print("Group keys:",gp.groups.keys())
print("Group values:",gp.groups.values())
print(gp.get_group("Female"))
print(type(gp.get_group("Female")))
