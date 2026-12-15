# Kaggle Learn: Data Cleaning - Lesson 1: Handling Missing Values
# `sf_permits` is the San Francisco building permits DataFrame loaded in the notebook.

# Q1: Count missing values in each column.
sf_permits.isnull().sum()

# Q2: Percentage of all values that are missing.
# isnull().sum().sum() = total missing; size = total number of cells.
percent_missing = (sf_permits.isnull().sum().sum() / sf_permits.size) * 100

# Q4: Rows left if every row with a missing value is dropped.
# The answer is 0, because every row has at least one missing value.
# (This only checks the result, it does not change sf_permits.)
sf_permits.dropna().shape[0]

# Q5: Drop every column that has missing values (axis=1 means columns).
sf_permits_with_na_dropped = sf_permits.dropna(axis=1)
dropped_columns = sf_permits.shape[1] - sf_permits_with_na_dropped.shape[1]

# Q6: Fill each missing value with the next value in its column (backfill),
# then fill anything still missing with 0.
sf_permits_with_na_imputed = sf_permits.bfill().fillna(0)
