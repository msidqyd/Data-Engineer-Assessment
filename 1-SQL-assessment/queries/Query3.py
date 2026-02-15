from google.cloud import bigquery
import os

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"C:\Users\Sidqy\OneDrive\Documents\ENV\DE\data-engineer-toolkit\airflow\dags\citric-bee-460614-c9-0d91bc91fc58.json"

project_id = "citric-bee-460614-c9"
dataset_id = "retail"

query = f"""
CREATE OR REPLACE TABLE `{project_id}.{dataset_id}.Query3` AS

WITH valid_transactions AS (
    SELECT transaction_id
    FROM `{project_id}.{dataset_id}.sales_line_items`
    GROUP BY transaction_id
    HAVING COUNT(*) >= 2
),
product_pairs AS (
    SELECT
        a.transaction_id,
        a.product_code AS product_1,
        b.product_code AS product_2
    FROM `{project_id}.{dataset_id}.sales_line_items` a
    JOIN `{project_id}.{dataset_id}.sales_line_items` b
        ON a.transaction_id = b.transaction_id
        AND a.product_code < b.product_code
    WHERE a.transaction_id IN (SELECT transaction_id FROM valid_transactions)
),
pair_frequency AS (
    SELECT
        product_1,
        product_2,
        COUNT(*) AS co_occurrence_count
    FROM product_pairs
    GROUP BY product_1, product_2
    HAVING COUNT(*) >= 3
)
SELECT
    pf.product_1,
    p1.product_name AS product_1_name,
    p1.category_l1 AS product_1_category,

    pf.product_2,
    p2.product_name AS product_2_name,
    p2.category_l1 AS product_2_category,

    pf.co_occurrence_count

FROM pair_frequency pf
JOIN `{project_id}.{dataset_id}.product_hierarchy` p1
    ON pf.product_1 = p1.product_code
JOIN `{project_id}.{dataset_id}.product_hierarchy` p2
    ON pf.product_2 = p2.product_code

ORDER BY co_occurrence_count DESC
"""

client = bigquery.Client(project=project_id)
job = client.query(query)
job.result()

print("Query3 Transformation Success !!!")
