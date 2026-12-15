# Kaggle Learn: Data Visualization - Lesson 2: Line Charts
# Needs: import pandas as pd, matplotlib.pyplot as plt, seaborn as sns

# Load the museum visitor data
museum_data = pd.read_csv(museum_filepath, index_col="Date", parse_dates=True)

# Look at the last rows
museum_data.tail()

# Numbers read from the data
ca_museum_jul18 = 2620      # California Science Center visitors, July 2018
avila_oct18 = 14658         # Avila Adobe minus Firehouse Museum, Oct 2018 (19280 - 4622)

# Line chart of all museums
plt.figure(figsize=(12, 6))
sns.lineplot(data=museum_data)
plt.title("Monthly Visitors to Los Angeles City Museums")

# Line chart of one museum only
plt.figure(figsize=(12, 6))
plt.title("Monthly Visitors to Avila Adobe")
sns.lineplot(data=museum_data['Avila Adobe'])
plt.xlabel("Date")

# Takeaway: Avila Adobe gets more visitors from March to August.
