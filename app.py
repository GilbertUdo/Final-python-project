import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data.csv")

# ---------------- APP LAYOUT ---------------- #
st.title("Music Data Explorer 🎵")
st.write("An interactive app to explore the music dataset with features like danceability, energy, tempo, and liked status.")

# Show a sample of the data
st.subheader("Dataset Preview")
st.write(df.head())

# ---------------- INTERACTIVE WIDGETS ---------------- #
# Dropdown to select feature for histogram
feature = st.selectbox("Select a feature to explore:", df.columns[:-1])  # exclude 'liked'

# Slider for tempo range filter
tempo_range = st.slider("Select Tempo Range", int(df["tempo"].min()), int(df["tempo"].max()), 
                        (int(df["tempo"].min()), int(df["tempo"].max())))

# Filter dataset based on tempo
filtered_df = df[(df["tempo"] >= tempo_range[0]) & (df["tempo"] <= tempo_range[1])]

# ---------------- VISUALIZATIONS ---------------- #
st.subheader(f"Distribution of {feature}")
fig, ax = plt.subplots()
sns.histplot(filtered_df[feature], bins=20, kde=True, ax=ax, color="skyblue")
st.pyplot(fig)

# Boxplot of feature by liked
st.subheader(f"{feature} vs Liked Songs")
fig, ax = plt.subplots()
sns.boxplot(x="liked", y=feature, data=filtered_df, ax=ax, palette="coolwarm")
st.pyplot(fig)

# Scatter plot: Danceability vs Energy
st.subheader("Danceability vs Energy (Colored by Liked)")
fig, ax = plt.subplots()
sns.scatterplot(x="danceability", y="energy", hue="liked", data=filtered_df, palette="Set1", ax=ax)
st.pyplot(fig)

# Correlation heatmap
st.subheader("Feature Correlation Heatmap")
fig, ax = plt.subplots(figsize=(10, 6))
sns.heatmap(filtered_df.corr(numeric_only=True), annot=True, cmap="coolwarm", ax=ax)
st.pyplot(fig)
