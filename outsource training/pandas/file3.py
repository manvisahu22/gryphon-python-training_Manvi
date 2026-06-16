import seaborn as sns
import pandas as pd 
import matplotlib.pyplot as plt
data={
    "Player": ["Messi","Mbappe","Haaland","Ronaldo"],
    "Goals": [5,7,6,4]
}
df=pd.DataFrame(data)
print(df.columns)
sns.barplot(x="Player", y="Goals", data=df)
plt.show()
sns.lineplot(x="Player", y="Goals", data=df)
plt.show()
sns.histplot(df["Goals"])
plt.show()
sns.boxplot(df["Goals"])
plt.show()
sns.PairGrid(df["Goals"])
