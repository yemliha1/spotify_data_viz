import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


df = pd.read_csv("Spotify Streaming Performance Dataset.csv")


df.columns = df.columns.str.strip()


plt.figure(figsize=(12, 6))
top_artists = df.nlargest(10, "Total Streams (in millions)")
sns.barplot(
    data=top_artists,
    x="Total Streams (in millions)",
    y="Artist Name",
    palette="viridis",
    hue="Artist Name",
    legend=False,
)
plt.title("Top 10 Artists by Total Streams", fontsize=14, fontweight="bold")
plt.xlabel("Total Streams (in millions)")
plt.ylabel("Artist Name")
plt.tight_layout()
plt.show()


plt.figure(figsize=(12, 6))
sns.countplot(
    data=df,
    y="Primary Genre",
    order=df["Primary Genre"].value_counts().index,
    palette="Set2",
    hue="Primary Genre",
    legend=False,
)
plt.title("Distribution of Primary Genres", fontsize=14, fontweight="bold")
plt.xlabel("Artist Count")
plt.ylabel("Primary Genre")
plt.tight_layout()
plt.show()