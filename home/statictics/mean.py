import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

dataset = pd.read_csv(r'C:\Users\ASUS\c Tutorial\python\home\statictics\titanic.csv')
print(dataset["Age"].head(5))
mn = dataset["Age"].mean()
print(mn)
sns.histplot(x= dataset["Age"], data = dataset, bins= [i for i in range(0,80, 10)])
plt.plot([mn for i in range(0,300)], [i for i in range(0,300)], c ="black")
plt.show()