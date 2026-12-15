# Kaggle Learn: Data Visualization - Lesson 4: Scatter Plots
# Needs: import pandas as pd, matplotlib.pyplot as plt, seaborn as sns

# Load the candy data
candy_data = pd.read_csv(candy_filepath, index_col="id")
candy_data.head()

# Answers read from the data
more_popular = '3 Musketeers'
more_sugar = 'Air Heads'

# Scatter plot: sugar vs popularity
sns.scatterplot(x=candy_data['sugarpercent'], y=candy_data['winpercent'])

# Same plot with a regression line
sns.regplot(x=candy_data['sugarpercent'], y=candy_data['winpercent'])

# Colour the dots by whether the candy has chocolate
sns.scatterplot(x=candy_data['pricepercent'], y=candy_data['winpercent'], hue=candy_data['chocolate'])

# Separate regression lines for chocolate and non-chocolate
sns.lmplot(x='pricepercent', y='winpercent', hue='chocolate', data=candy_data)

# Swarm plot: popularity of chocolate vs non-chocolate candy
sns.swarmplot(x=candy_data['chocolate'], y=candy_data['winpercent'])

# Takeaways:
# - Sugar has only a slight positive link with popularity.
# - Chocolate candies are clearly more popular; the swarm plot shows this best.
