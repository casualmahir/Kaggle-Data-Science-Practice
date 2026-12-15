# Kaggle Learn: Data Visualization - Lesson 5: Distributions
# Needs: import pandas as pd, matplotlib.pyplot as plt, seaborn as sns

# Load the cancer data
cancer_data = pd.read_csv(cancer_filepath, index_col="Id")
cancer_data.head()

# Answers read from the data
max_perim = 87.46
mean_radius = 9.504

# Histogram: tumor area for benign vs malignant
sns.histplot(data=cancer_data, x='Area (mean)', hue='Diagnosis')

# Takeaway: malignant tumors have higher Area (mean) on average,
# and a larger range of values.

# KDE plots: Radius (worst) for benign vs malignant, in one figure
sns.kdeplot(data=cancer_data, x='Radius (worst)', hue='Diagnosis', fill=True)

# Takeaway: at a radius of 25 the malignant curve is much higher than the
# benign one, so an accurate algorithm would likely classify it as malignant.
