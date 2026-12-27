# Kaggle Intro to SQL - Exercise: Order By
# Dataset: bigquery-public-data.world_bank_intl_education

from google.cloud import bigquery

client = bigquery.Client()
safe_config = bigquery.QueryJobConfig(maximum_bytes_billed=10**10)

# 1) Which countries spend the largest share of GDP on education (2010-2017)?
country_spend_pct_query = """
SELECT country_name, AVG(value) AS avg_ed_spending_pct
FROM `bigquery-public-data.world_bank_intl_education.international_education`
WHERE indicator_code = 'SE.XPD.TOTL.GD.ZS' AND year >= 2010 AND year <= 2017
GROUP BY country_name
ORDER BY avg_ed_spending_pct DESC
"""
country_spending_results = client.query(
    country_spend_pct_query, job_config=safe_config
).to_dataframe()
print(country_spending_results.head())
# Cuba 12.84, Micronesia 12.47, Solomon Islands 10.00, Moldova 8.37, Namibia 8.35

# 2) Which indicator codes have at least 175 rows in 2016?
code_count_query = """
SELECT indicator_code, indicator_name, COUNT(1) AS num_rows
FROM `bigquery-public-data.world_bank_intl_education.international_education`
WHERE year = 2016
GROUP BY indicator_name, indicator_code
HAVING COUNT(1) >= 175
ORDER BY COUNT(1) DESC
"""
code_count_results = client.query(
    code_count_query, job_config=safe_config
).to_dataframe()
print(code_count_results.head())
