import pandas as pd

data = {'Name':['John', 'Anna', "Peter"],
'Age':[28,24,35]}

df1= pd.DataFrame(data)
group= df1.groupby("Name").mean()
print(group)