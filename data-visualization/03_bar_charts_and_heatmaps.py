# Kaggle Learn: Data Visualization - Lesson 3: Bar Charts and Heatmaps
# Needs: import pandas as pd, matplotlib.pyplot as plt, seaborn as sns

# Load IGN game scores (Platform as the index)
ign_data = pd.read_csv(ign_filepath, index_col="Platform")
print(ign_data)

# Answers read from the table
high_score = 7.759930       # highest average score for racing games
worst_genre = 'Simulation'  # genre with the lowest score on Game Boy Advance

# Bar chart: average score for racing games by platform
plt.figure(figsize=(8, 6))
sns.barplot(x=ign_data['Racing'], y=ign_data.index)
plt.xlabel("")
plt.title("Average Score for Racing Games")

# Takeaway: Wii has the lowest racing scores; Xbox One is the best alternative.

# Heatmap: all genres and platforms together
plt.figure(figsize=(10, 10))
sns.heatmap(ign_data, annot=True)
plt.xlabel("Genre")
plt.title("Average Game Score, by Platform and Genre")

# Takeaway: highest is Simulation on PlayStation 4 (9.2);
# lowest is Shooting and Fighting on Game Boy Color (4.5).
