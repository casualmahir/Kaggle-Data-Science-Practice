# Kaggle Intro to SQL - Exercise: Joining Data
# Dataset: bigquery-public-data.stackoverflow

from google.cloud import bigquery

client = bigquery.Client()
dataset_ref = client.dataset("stackoverflow", project="bigquery-public-data")
dataset = client.get_dataset(dataset_ref)

# 1) Explore: which tables are available?
tables = list(client.list_tables(dataset))
list_of_tables = [table.table_id for table in tables]
print(list_of_tables)

# 2) posts_questions has a `tags` column; posts_answers has `parent_id`
#    (the question being answered) and `owner_user_id` (who answered).
#    Joining the two links each answer to its question's tags.

# 3) Questions tagged "bigquery"
questions_query = """
SELECT id, title, owner_user_id
FROM `bigquery-public-data.stackoverflow.posts_questions`
WHERE tags LIKE '%bigquery%'
"""
safe_config = bigquery.QueryJobConfig(maximum_bytes_billed=10**10)
questions_results = client.query(
    questions_query, job_config=safe_config
).to_dataframe()
print(questions_results.head())

# 4) First join: all answers to "bigquery" questions
answers_query = """
SELECT a.id, a.body, a.owner_user_id
FROM `bigquery-public-data.stackoverflow.posts_questions` AS q
INNER JOIN `bigquery-public-data.stackoverflow.posts_answers` AS a
    ON q.id = a.parent_id
WHERE q.tags LIKE '%bigquery%'
"""
safe_config = bigquery.QueryJobConfig(maximum_bytes_billed=27 * 10**10)
answers_results = client.query(answers_query, job_config=safe_config).to_dataframe()
print(answers_results.head())

# 5) Users who answered "bigquery" questions, with their answer counts
bigquery_experts_query = """
SELECT a.owner_user_id AS user_id, COUNT(1) AS number_of_answers
FROM `bigquery-public-data.stackoverflow.posts_questions` AS q
INNER JOIN `bigquery-public-data.stackoverflow.posts_answers` AS a
    ON q.id = a.parent_id
WHERE q.tags LIKE '%bigquery%'
GROUP BY a.owner_user_id
"""
bigquery_experts_results = client.query(
    bigquery_experts_query, job_config=safe_config
).to_dataframe()
print(bigquery_experts_results.head())

# 6) Making it a general service: wrap the query in a function that takes
#    the tag as a parameter instead of hard-coding "bigquery".
def expert_finder(topic, client):
    query = """
    SELECT a.owner_user_id AS user_id, COUNT(1) AS number_of_answers
    FROM `bigquery-public-data.stackoverflow.posts_questions` AS q
    INNER JOIN `bigquery-public-data.stackoverflow.posts_answers` AS a
        ON q.id = a.parent_id
    WHERE q.tags LIKE @pattern
    GROUP BY a.owner_user_id
    """
    config = bigquery.QueryJobConfig(
        maximum_bytes_billed=27 * 10**10,
        query_parameters=[bigquery.ScalarQueryParameter("pattern", "STRING", f"%{topic}%")],
    )
    return client.query(query, job_config=config).to_dataframe()
