import pandas as pd
data={
    "players":["ronaldo","messi","mbappe","haaland"],
    "goals":[5,7,6,8]
}
df=pd.DataFrame(data)
print(df)
print("Total Goals",df["goals"].sum())
print("Average Goals",df["goals"].mean())
print("Highest Goals",df["goals"].max())
print("\nTop Scorer:")
print(df[df["goals"]==df["goals"].max()])
