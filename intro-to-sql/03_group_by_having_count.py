# Kaggle Intro to SQL - Exercise: Group By, Having & Count
# Dataset: bigquery-public-data.hacker_news (full)

from google.cloud import bigquery

client = bigquery.Client()
safe_config = bigquery.QueryJobConfig(maximum_bytes_billed=10**10)

# 1) Authors with more than 10,000 posts, with their post counts
prolific_commenters_query = """
SELECT `by` AS author, COUNT(1) AS NumPosts
FROM `bigquery-public-data.hacker_news.full`
GROUP BY author
HAVING COUNT(1) > 10000
"""
prolific_commenters = client.query(
    prolific_commenters_query, job_config=safe_config
).to_dataframe()
print(prolific_commenters.head())

# 2) How many posts have been deleted?
deleted_posts_query = """
SELECT COUNT(1) AS num_deleted_posts
FROM `bigquery-public-data.hacker_news.full`
WHERE deleted = True
"""
deleted_posts = client.query(deleted_posts_query).to_dataframe()
print(deleted_posts)  # 0 in this version of the data
num_deleted_posts = deleted_posts["num_deleted_posts"][0]
