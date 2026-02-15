from google.cloud import bigquery
import os

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"C:\Users\Sidqy\OneDrive\Documents\ENV\DE\data-engineer-toolkit\airflow\dags\citric-bee-460614-c9-0d91bc91fc58.json"

project_id = "citric-bee-460614-c9"
dataset_id = "retail"

query = f"""
CREATE OR REPLACE TABLE `{project_id}.{dataset_id}.Query1` AS
SELECT 
    s.staff_id,
    b.branch_name,
    s.performance_score,
    
    COUNT(st.transaction_id) AS total_transactions,
    IFNULL(SUM(st.total_amount), 0) AS total_sales,
    
    SAFE_DIVIDE(
        SUM(st.total_amount),
        COUNT(st.transaction_id)
    ) AS avg_transaction_value

FROM `{project_id}.{dataset_id}.staff_records` s
LEFT JOIN `{project_id}.{dataset_id}.branch_details` b
    ON s.branch_code = b.branch_code
LEFT JOIN `{project_id}.{dataset_id}.sales_transactions` st
    ON s.staff_id = st.staff_id

GROUP BY
    s.staff_id,
    b.branch_name,
    s.performance_score
"""

client = bigquery.Client(project=project_id)
job = client.query(query)
job.result()

print("Transformation Success !!!")
