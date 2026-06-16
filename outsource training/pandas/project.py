import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
players={
    "Player": ["Messi","Mbappe","Haaland","Ronaldo","Kane"],
    "Goals": [5,7,6,4,3],
    "Assists":[3,4,2,1,2]

}
df= pd.DataFrame(players)
print(df)

print("Total Goals",df["Goals"].sum())
print("Average Goals",df["Goals"].mean())
print("Highest Goals",df["Goals"].max())
print("Lowest Goals",df["Goals"].min())

top_scorer = df[df["Goals"]==df["Goals"].max()]

print("/nTop Scorer:")
print(top_scorer)
plt.bar(df["Player"], df["Goals"])
plt.title("FIA player goals")
plt.xlabel("Players")
plt.ylabel("Goals")
plt.show()