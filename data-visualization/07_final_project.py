# Kaggle Learn: Data Visualization - Final Project
# Needs: import pandas as pd, matplotlib.pyplot as plt, seaborn as sns

# Dataset I attached: FiveThirtyEight Comic Characters (DC Wikia)
my_filepath = "/kaggle/input/datasets/fivethirtyeight/fivethirtyeight-comic-characters-dataset/dc-wikia-data.csv"

# Load the data
my_data = pd.read_csv(my_filepath)
my_data.head()

# Histogram: when DC characters first appeared
sns.histplot(data=my_data, x="YEAR")
