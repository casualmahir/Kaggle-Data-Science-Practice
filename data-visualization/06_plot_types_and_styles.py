# Kaggle Learn: Data Visualization - Lesson 6: Choosing Plot Types and Custom Styles
# Needs: import pandas as pd, matplotlib.pyplot as plt, seaborn as sns

# Load the Spotify data
spotify_filepath = "../input/spotify.csv"
spotify_data = pd.read_csv(spotify_filepath, index_col="Date", parse_dates=True)

# Change the look of the chart with a theme
sns.set_style("dark")

# Line chart with the dark theme
plt.figure(figsize=(12, 6))
sns.lineplot(data=spotify_data)

# Other themes to try: "darkgrid", "whitegrid", "dark", "white", "ticks"
