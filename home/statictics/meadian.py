import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

dataset = pd.read_csv(r'C:\Users\ASUS\c Tutorial\python\home\statictics\titanic.csv')
md = np.median(dataset["Age"])
# md = dataset["Age"].median()
mn= dataset["Age"].mean()
print(md)
print(mn)
sns.histplot(x= dataset["Age"], data = dataset, bins= [i for i in range(0,81,20)])
plt.plot([mn for i in range(0,300)], [i for i in range (0,300)], c= "red")
plt.plot([md for i in range(0,300)], [i for i in range (0,300)], c= "black")
plt.show()
