# Kaggle Learn: Data Cleaning - Lesson 5: Inconsistent Data Entry
# `professors` is the DataFrame loaded in the notebook.

# Q1: Look at all the unique values in a column, sorted, to spot inconsistencies.
graduated_from = professors['Graduated from'].unique()
graduated_from.sort()

# Q2: Remove extra spaces at the start and end of each entry.
professors['Graduated from'] = professors['Graduated from'].str.strip()

# Q3: 'usa' and 'usofa' are the same country, so make them match.
professors['Country'] = professors['Country'].replace('usofa', 'usa')
