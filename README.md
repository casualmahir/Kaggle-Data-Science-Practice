# Kaggle Data Science Practice

My exercise solutions from Kaggle Learn's data science courses, organized lesson by lesson.

## Pandas

| # | Lesson | File |
|---|--------|------|
| 1 | Creating, Reading and Writing | [01_creating_reading_writing.py](pandas/01_creating_reading_writing.py) |
| 2 | Indexing, Selecting and Assigning | [02_indexing_selecting_assigning.py](pandas/02_indexing_selecting_assigning.py) |
| 3 | Summary Functions and Maps | [03_summary_functions_and_maps.py](pandas/03_summary_functions_and_maps.py) |
| 4 | Grouping and Sorting | [04_grouping_and_sorting.py](pandas/04_grouping_and_sorting.py) |
| 5 | Data Types and Missing Values | [05_data_types_and_missing_values.py](pandas/05_data_types_and_missing_values.py) |
| 6 | Renaming and Combining | [06_renaming_and_combining.py](pandas/06_renaming_and_combining.py) |

## Data Cleaning

| # | Lesson | File |
|---|--------|------|
| 1 | Handling Missing Values | [01_handling_missing_values.py](data-cleaning/01_handling_missing_values.py) |
| 2 | Scaling and Normalization | [02_scaling_and_normalization.py](data-cleaning/02_scaling_and_normalization.py) |
| 3 | Parsing Dates | [03_parsing_dates.py](data-cleaning/03_parsing_dates.py) |
| 4 | Character Encodings | [04_character_encodings.py](data-cleaning/04_character_encodings.py) |
| 5 | Inconsistent Data Entry | [05_inconsistent_data_entry.py](data-cleaning/05_inconsistent_data_entry.py) |

## Data Visualization (seaborn)

| # | Lesson | File |
|---|--------|------|
| 1 | Hello, Seaborn | [01_hello_seaborn.py](data-visualization/01_hello_seaborn.py) |
| 2 | Line Charts | [02_line_charts.py](data-visualization/02_line_charts.py) |
| 3 | Bar Charts and Heatmaps | [03_bar_charts_and_heatmaps.py](data-visualization/03_bar_charts_and_heatmaps.py) |
| 4 | Scatter Plots | [04_scatter_plots.py](data-visualization/04_scatter_plots.py) |
| 5 | Distributions | [05_distributions.py](data-visualization/05_distributions.py) |
| 6 | Choosing Plot Types and Custom Styles | [06_plot_types_and_styles.py](data-visualization/06_plot_types_and_styles.py) |
| 7 | Final Project | [07_final_project.py](data-visualization/07_final_project.py) |

## Intro to SQL

Exercises from Kaggle's Intro to SQL course, run on BigQuery public datasets. Folder: `intro-to-sql/`.

| File | Topic | Dataset |
|---|---|---|
| `01_getting_started.py` | Datasets, tables, schemas | Chicago crime |
| `02_select_from_where.py` | SELECT, FROM, WHERE | OpenAQ air quality |
| `03_group_by_having_count.py` | GROUP BY, HAVING, COUNT | Hacker News |
| `04_order_by.py` | AVG, ORDER BY | World Bank education |
| `05_as_and_with.py` | AS, WITH (CTEs), EXTRACT | Chicago taxi trips |
| `06_joining_data.py` | INNER JOIN, LIKE | Stack Overflow |

### Some results
- Education spending (2010 to 2017): Cuba spent the largest share of GDP, 12.84%, ahead of Micronesia (12.47%) and the Solomon Islands (10.00%).
- Chicago taxis (Jan to Mar 2016): the busiest hour was 18:00 (429,861 trips) and the slowest was 17:00 (14.6 mph). 5:00 was the fastest, at 34 mph.
- Chicago taxi data covers 2013 to 2023, with nothing in 2020 and 2021.

### What I learned
- SELECT, FROM and WHERE pull the rows I need. `LIKE` with `%` searches text.
- GROUP BY with COUNT, AVG and HAVING turns raw rows into summaries, the way `groupby` does in pandas but on much larger data.
- A WITH clause (CTE) keeps a harder query readable.
- A JOIN links two tables, such as questions and answers, so I can answer questions neither table answers alone.
- `maximum_bytes_billed` cancels a query before it uses too much quota.

The code runs in Kaggle notebooks (BigQuery public data), so it is not runnable elsewhere without a Google Cloud account.

## About

- These are my own answers, with comments in my own words.
- The files are meant to be read alongside the Kaggle notebooks. They won't run outside Kaggle, because the datasets live there.
- This is Phase 3 (Data Science) of my [mobile-ai-roadmap](https://github.com/casualmahir/mobile-ai-roadmap).

## Projects

- [Bangladesh-Food-Prices-Analysis](https://github.com/casualmahir/Bangladesh-Food-Prices-Analysis): my first data project, using the pandas, data cleaning and visualization skills from these courses.

## Next

Machine learning with scikit-learn: [Kaggle-Machine-Learning-Practice](https://github.com/casualmahir/Kaggle-Machine-Learning-Practice).
