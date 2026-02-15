# Data Visualization of Indonesian Cooperation Data

## Overview
This project builds an end-to-end data workflow to analyze and visualize **Indonesian cooperative (Koperasi) data**.

The pipeline:
1. Extracts data from Excel
2. Cleans and standardizes column names using Python (Pandas)
3. Loads the data into **Google BigQuery**
4. Visualizes insights through a dashboard

This project is designed as a **Data Engineering portfolio** to demonstrate data ingestion, cloud loading, and analytical visualization.

---

## Architecture

Excel → Pandas → BigQuery → Dashboard

**Tools & Technologies**
- Python (Pandas)
- Google BigQuery
- Pandas-GBQ
- Excel
- Google Cloud Service Account
- Visualization Dashboard

---

## Dataset

**Source:** `Data Koperasi Indonesia.xlsx`

The dataset contains:
- Cooperative group/category
- Cooperative type:
  - Konsumen
  - Produsen
  - Simpan Pinjam
  - Jasa
  - Pemasaran
- Province and location
- Total members
- Gender distribution

---

## Data Processing

### 1. Read Excel

```python
df = pd.read_excel(path, sheet_name='Sheet1')

```
### 2. Clean Column Names

```python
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
```


### 3. Clean Column Names


```python
df.to_gbq(
    destination_table='Cooperation.Data Koperasi Indonesia',
    project_id='citric-bee-460614-c9',
    if_exists='append'
)
```

# Dashboard Guide – Indonesian Cooperation Data
![alt text](image.png)

https://lookerstudio.google.com/reporting/f311680b-67e3-4a62-86f6-75b2a593c4d8
## Dashboard Insights

The dashboard provides analytical insights into the distribution and characteristics of cooperatives across Indonesia.

### 1. Cooperation Types Across Sectors
Displays the proportion of cooperative types within each cooperative group:
- Konsumen (Consumer)
- Produsen (Producer)
- Simpan Pinjam (Savings & Loan)
- Jasa (Service)
- Pemasaran (Marketing)

**Key Insight**
- Consumer cooperatives dominate most sectors.
- Savings & Loan cooperatives are concentrated in specific groups.
- Producer cooperatives are strong in agriculture-related sectors.

---

### 2. Cooperation Distribution Matrix
A detailed table showing the number of cooperatives by:
- Cooperative group (e.g., KPRI, KUD, Kopkar, Serba Usaha)
- Cooperative type

**Use Case**
- Compare sector specialization
- Identify dominant cooperative activities within each group

---

### 3. Geographic Distribution
Interactive map showing cooperative locations across Indonesia.

**Key Insight**
- High concentration in Java Island
- Lower density in eastern regions

---

### 4. Cooperation Heatmap
Heatmap visualization highlighting areas with high cooperative density.

**Use Case**
- Regional development analysis
- Identify economic activity clusters

---

### 5. Top Provinces by Number of Cooperatives
Top 5 provinces:
1. Jawa Timur  
2. Jawa Tengah  
3. Jawa Barat  
4. Bali  
5. Aceh  

---

### 6. Member Gender Analysis
- Women: ~55.2%
- Men: ~44.8%

**Insight**
- Female participation is slightly higher in cooperative membership.

---

## How to Run the Dashboard

### 1. Prerequisites
Install required Python libraries:

```bash
pip install pandas pandas-gbq openpyxl google-cloud-bigquery
```
### 2. Set Google Cloud Credentials
```
set GOOGLE_APPLICATION_CREDENTIALS=path\to\service-account.json
```

### Author

M. Sidqy Dhiaulhaq
Data Engineer | Python | BigQuery
