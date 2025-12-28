import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

dataset = pd.read_csv(r'C:\Users\ASUS\c Tutorial\python\home\statictics\titanic.csv')
md = np.median(dataset["Age"])
# md = dataset["Age"].median()
mn= dataset["Age"].mean()
mo= dataset["Age"].mode()
print(md)

print(mn)
print(mo)
print(dataset["Sex"].mode())
print(dataset["Sex"].value_counts(0))
sns.histplot(x= dataset["Age"], data = dataset, bins= [i for i in range(0,81,10)])
plt.plot([mn for i in range(0,300)], [i for i in range (0,300)], c= "red" , label= "Mean")
plt.plot([mo for i in range(0,300)], [i for i in range (0,300)], c= "green", label= "Mode")
plt.plot([md for i in range(0,300)], [i for i in range (0,300)], c= "black", label= "Median")
plt.legend()
plt.show()
                     