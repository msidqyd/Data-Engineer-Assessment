from google.cloud import bigquery
import os

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"C:\Users\Sidqy\OneDrive\Documents\ENV\DE\data-engineer-toolkit\airflow\dags\citric-bee-460614-c9-0d91bc91fc58.json"

project_id = "citric-bee-460614-c9"
dataset_id = "retail"

query = f"""
CREATE OR REPLACE TABLE `{project_id}.{dataset_id}.Query4` AS
SELECT st.*, b.branch_name
FROM `{project_id}.{dataset_id}.sales_transactions` st
LEFT JOIN `{project_id}.{dataset_id}.branch_details` b
    ON st.branch_code = b.branch_code
"""

client = bigquery.Client(project=project_id)
job = client.query(query)
job.result()

print("Query3 Transformation Success !!!")
