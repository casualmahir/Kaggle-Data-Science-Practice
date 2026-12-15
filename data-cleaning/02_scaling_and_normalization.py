# Kaggle Learn: Data Cleaning - Lesson 2: Scaling and Normalization
# `kickstarters_2017` is the Kickstarter DataFrame loaded in the notebook.
# The notebook also imports: pandas, scipy.stats, seaborn, matplotlib.pyplot
# and minmax_scaling from mlxtend.preprocessing.

# Q1: Scaling changes the range of values (here to between 0 and 1)
# without changing the shape of the distribution.
original_goal_data = pd.DataFrame(kickstarters_2017.goal)
scaled_goal_data = minmax_scaling(original_goal_data, columns=['goal'])

# Q2: Normalization changes the shape of the distribution so it looks more
# like a bell curve. Box-Cox only accepts positive values.
index_of_positive_pledges = kickstarters_2017.pledged > 0
positive_pledges = kickstarters_2017.pledged.loc[index_of_positive_pledges]
normalized_pledges = pd.Series(
    stats.boxcox(positive_pledges)[0],
    name='pledged',
    index=positive_pledges.index
)

# Plot the normalized data.
ax = sns.histplot(normalized_pledges, kde=True)
ax.set_title("Normalized pledged data")
plt.show()
