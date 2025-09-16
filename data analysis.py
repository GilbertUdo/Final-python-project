import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data.csv")

# 1. Count liked vs not liked
liked_counts = df['liked'].value_counts()
print("Liked vs Not Liked:\n", liked_counts)

# 2. Average feature values by liked
avg_features = df.groupby('liked').mean(numeric_only=True)
print("\nAverage features by liked:\n", avg_features)

# 3. Most common key
most_common_key = df['key'].mode()[0]
print("\nMost common key:", most_common_key)

# ---------------- VISUALIZATIONS ---------------- #

# Bar chart: liked vs not liked
plt.figure(figsize=(6,4))
sns.countplot(x='liked', data=df, palette='viridis')
plt.title("Count of Liked vs Not Liked Songs")
plt.show()

# Boxplot: Danceability by liked
plt.figure(figsize=(6,4))
sns.boxplot(x='liked', y='danceability', data=df, palette='coolwarm')
plt.title("Danceability Distribution by Liked")
plt.show()

# Histogram: Tempo distribution
plt.figure(figsize=(6,4))
sns.histplot(df['tempo'], bins=20, kde=True, color='blue')
plt.title("Distribution of Tempo")
plt.show()

# Correlation heatmap
plt.figure(figsize=(10,8))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title("Feature Correlation Heatmap")
plt.show()

# Scatter plot: Danceability vs Energy
plt.figure(figsize=(6,4))
sns.scatterplot(x='danceability', y='energy', hue='liked', data=df, palette='Set1')
plt.title("Danceability vs Energy by Liked")
plt.show()
