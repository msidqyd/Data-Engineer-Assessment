from google.cloud import bigquery
import os

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"C:\Users\Sidqy\OneDrive\Documents\ENV\DE\data-engineer-toolkit\airflow\dags\citric-bee-460614-c9-0d91bc91fc58.json"

project_id = "citric-bee-460614-c9"
dataset_id = "retail"

query = f"""
CREATE OR REPLACE TABLE `{project_id}.{dataset_id}.Query2` AS

WITH last_3_months AS (
    SELECT *
    FROM `{project_id}.{dataset_id}.inventory_movements`
    WHERE transaction_date >= DATE_SUB(CURRENT_DATE(), INTERVAL 3 MONTH)
),

movement_summary AS (
    SELECT
        branch_code,
        SUM(CASE WHEN transaction_type = 'IN' THEN quantity ELSE 0 END) AS total_incoming,
        SUM(CASE WHEN transaction_type = 'OUT' THEN quantity ELSE 0 END) AS total_outgoing,
        SUM(CASE WHEN transaction_type = 'EXP' THEN quantity ELSE 0 END) AS total_expired,
        SUM(
            CASE 
                WHEN transaction_type IN ('IN', 'RTN') THEN quantity
                WHEN transaction_type IN ('OUT', 'EXP') THEN -quantity
                ELSE 0
            END
        ) AS current_stock_level
    FROM last_3_months
    GROUP BY branch_code
),
turnover_calc AS (
    SELECT
        b.branch_name,
        m.branch_code,
        IFNULL(m.total_incoming, 0) AS total_incoming,
        IFNULL(m.total_outgoing, 0) AS total_outgoing,
        IFNULL(m.current_stock_level, 0) AS current_stock_level,
        IFNULL(m.total_expired, 0) AS total_expired,
        SAFE_DIVIDE(
            m.total_outgoing,
            NULLIF((m.total_incoming + m.current_stock_level) / 2, 0)
        ) AS turnover_rate

    FROM movement_summary m
    JOIN `{project_id}.{dataset_id}.branch_details` b
        ON m.branch_code = b.branch_code
)
SELECT
    branch_name,
    total_incoming,
    total_outgoing,
    current_stock_level,
    total_expired,
    ROUND(turnover_rate, 2) AS turnover_rate
FROM turnover_calc
ORDER BY turnover_rate DESC
"""

client = bigquery.Client(project=project_id)
job = client.query(query)
job.result()

print("Query2 Transformation Success !!!")
