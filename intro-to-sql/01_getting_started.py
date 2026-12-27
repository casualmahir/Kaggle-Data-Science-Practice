# Kaggle Intro to SQL - Exercise: Getting Started With SQL and BigQuery
# Dataset: bigquery-public-data.chicago_crime

from google.cloud import bigquery

client = bigquery.Client()
dataset_ref = client.dataset("chicago_crime", project="bigquery-public-data")
dataset = client.get_dataset(dataset_ref)

# 1) How many tables are in the dataset?
tables = list(client.list_tables(dataset))
print(len(tables))  # 1
num_tables = 1

# 2) How many columns of the crime table have TIMESTAMP data?
table_ref = dataset_ref.table("crime")
table = client.get_table(table_ref)
print(table.schema)
num_timestamp_fields = 2

# 3) Which two fields would you use to plot crimes on a map?
fields_for_plotting = ["latitude", "longitude"]
