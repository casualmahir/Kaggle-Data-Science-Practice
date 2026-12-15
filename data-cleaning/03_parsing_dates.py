# Kaggle Learn: Data Cleaning - Lesson 3: Parsing Dates
# `earthquakes` is the earthquakes DataFrame loaded in the notebook.

# Q1: Dates are stored as text, so the dtype is "object", not a date type.
earthquakes['Date'].dtype

# Q2: Three rows used a different date format. I fixed those by hand,
# then converted the whole column with a format string.
earthquakes.loc[3378, 'Date'] = "02/23/1975"
earthquakes.loc[7512, 'Date'] = "04/28/1985"
earthquakes.loc[20650, 'Date'] = "03/13/2011"
earthquakes['date_parsed'] = pd.to_datetime(earthquakes['Date'], format="%m/%d/%Y")

# Q3: .dt.day gets the day of the month from a datetime column.
day_of_month_earthquakes = earthquakes['date_parsed'].dt.day

# Q4: Plot the days of the month to check the parsing. The bars should cover
# days 1 to 31 with no values outside that range.
sns.histplot(day_of_month_earthquakes, kde=False, bins=31)
plt.title('Day of the month of earthquakes')
plt.show()
