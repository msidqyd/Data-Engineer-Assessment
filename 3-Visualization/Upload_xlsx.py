import pandas as pd
import os
import re
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"C:\Users\Sidqy\OneDrive\Documents\ENV\DE\data-engineer-toolkit\airflow\dags\citric-bee-460614-c9-0d91bc91fc58.json"
table_id = "Data Koperasi Indonesia"
Schema = "Cooperation"
Project =  "citric-bee-460614-c9"

path = r"C:\Users\Sidqy\OneDrive\Documents\ENV\DE\Cooperation_Viz\Data Koperasi Indonesia.xlsx"


def clean_column_names(df):
    clean_cols = []
    for col in df.columns:
        c = str(col).lower().strip()
        c = re.sub(r'[\s\/\-]+', '_', c)
        c = re.sub(r'[^a-z0-9_]', '', c)
        c = re.sub(r'_+', '_', c)
        c = c.strip('_')
        clean_cols.append(c)
    df.columns = clean_cols
    return df





df = pd.read_excel(path, sheet_name='Sheet1')
df = clean_column_names(df)

df.to_gbq(destination_table = f'{Schema}.{table_id}', project_id = Project, if_exists='append')