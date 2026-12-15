# Kaggle Learn: Data Visualization - Lesson 1: Hello, Seaborn
# Needs: import pandas as pd, matplotlib.pyplot as plt, seaborn as sns

# Path of the file and loading it (Date column as the index, parsed as dates)
fifa_filepath = "../input/fifa.csv"
fifa_data = pd.read_csv(fifa_filepath, index_col="Date", parse_dates=True)

# Line chart of FIFA rankings over time
plt.figure(figsize=(16, 6))
sns.lineplot(data=fifa_data)

# Takeaway: Brazil was ranked #1 for 5+ years in a row.
