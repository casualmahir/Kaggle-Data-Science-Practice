# Kaggle Intro to SQL - Exercise: Select, From & Where
# Dataset: bigquery-public-data.openaq (global_air_quality)

from google.cloud import bigquery

client = bigquery.Client()

# Cancel any query that would scan more than 10 GB
safe_config = bigquery.QueryJobConfig(maximum_bytes_billed=10**10)

# 1) Which countries report pollution in "ppm"?
first_query = """
SELECT country
FROM `bigquery-public-data.openaq.global_air_quality`
WHERE unit = "ppm"
"""
first_results = client.query(first_query, job_config=safe_config).to_dataframe()
print(first_results.head())
# Tip: SELECT DISTINCT country returns each country only once.

# 2) Which pollution readings were exactly 0?
zero_pollution_query = """
SELECT *
FROM `bigquery-public-data.openaq.global_air_quality`
WHERE value = 0
"""
zero_pollution_results = client.query(
    zero_pollution_query, job_config=safe_config
).to_dataframe()
print(zero_pollution_results.head())
