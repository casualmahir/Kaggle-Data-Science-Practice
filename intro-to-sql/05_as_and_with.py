# Kaggle Intro to SQL - Exercise: As & With
# Dataset: bigquery-public-data.chicago_taxi_trips

from google.cloud import bigquery

client = bigquery.Client()
dataset_ref = client.dataset("chicago_taxi_trips", project="bigquery-public-data")
dataset = client.get_dataset(dataset_ref)
safe_config = bigquery.QueryJobConfig(maximum_bytes_billed=10**10)

# 1) Find the table name
for table in client.list_tables(dataset):
    print(table.table_id)
table_name = "taxi_trips"

# 2) Peek at the data
table = client.get_table(dataset_ref.table("taxi_trips"))
print(client.list_rows(table, max_results=5).to_dataframe())

# 3) How old is the data? Trips per year
rides_per_year_query = """
SELECT EXTRACT(YEAR FROM trip_start_timestamp) AS year,
       COUNT(1) AS num_trips
FROM `bigquery-public-data.chicago_taxi_trips.taxi_trips`
GROUP BY year
ORDER BY year
"""
rides_per_year_result = client.query(
    rides_per_year_query, job_config=safe_config
).to_dataframe()
print(rides_per_year_result)  # 2013 to 2023, nothing in 2020-2021

# 4) Trips per month in 2016
rides_per_month_query = """
SELECT EXTRACT(MONTH FROM trip_start_timestamp) AS month,
       COUNT(1) AS num_trips
FROM `bigquery-public-data.chicago_taxi_trips.taxi_trips`
WHERE EXTRACT(YEAR FROM trip_start_timestamp) = 2016
GROUP BY month
ORDER BY month
"""
rides_per_month_result = client.query(
    rides_per_month_query, job_config=safe_config
).to_dataframe()
print(rides_per_month_result)

# 5) Trips and average speed per hour of day (Jan-Mar 2016), using a CTE
speeds_query = """
WITH RelevantRides AS
(
    SELECT EXTRACT(HOUR FROM trip_start_timestamp) AS hour_of_day,
           trip_miles, trip_seconds
    FROM `bigquery-public-data.chicago_taxi_trips.taxi_trips`
    WHERE trip_start_timestamp > '2016-01-01'
      AND trip_start_timestamp < '2016-04-01'
      AND trip_seconds > 0
      AND trip_miles > 0
)
SELECT hour_of_day,
       COUNT(1) AS num_trips,
       3600 * SUM(trip_miles) / SUM(trip_seconds) AS avg_mph
FROM RelevantRides
GROUP BY hour_of_day
ORDER BY hour_of_day
"""
speeds_result = client.query(speeds_query, job_config=safe_config).to_dataframe()
print(speeds_result)
# Busiest hour: 18:00 (429,861 trips). Slowest: 17:00 (14.6 mph).
