import os
import pandas as pd
import matplotlib.pyplot as plt

file = "athlete_events.csv"
if not os.path.exists(file):
    print("Copy athlete_events.csv into this folder first.")
    raise SystemExit

df = pd.read_csv(file)
df = df[df["Season"] == "Summer"]
medals = df.dropna(subset=["Medal"])

print("Athletes: {:,}".format(df["ID"].nunique()))
print("Total medals: {:,}".format(len(medals)))
print("Average medals per Games: {:,.0f}".format(len(medals) / medals["Year"].nunique()))

plt.figure(figsize=(14, 9))

plt.subplot(2, 2, 1)
medals.groupby("Year").size().plot(marker="o")
plt.title("Medals by year")
plt.xticks(rotation=45)

plt.subplot(2, 2, 2)
medals.groupby("Team").size().nlargest(10).plot(kind="bar")
plt.title("Top 10 teams by medals")

plt.subplot(2, 2, 3)
df.groupby("Year")["ID"].nunique().plot(kind="bar")
plt.title("Athletes by year")

plt.subplot(2, 2, 4)
medals["Medal"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Medal types")
plt.ylabel("")

plt.tight_layout()
plt.savefig("olympics_charts.png")
plt.show()
