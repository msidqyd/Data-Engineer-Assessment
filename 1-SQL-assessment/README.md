# Retail Data Warehouse – Mock Data Generation & Analytics (BigQuery)

## Overview
This project simulates a **retail data warehouse** by generating realistic mock data and loading it into **Google BigQuery**.  
It includes dimensional and transactional data, followed by analytical transformations to produce business insights.

The project demonstrates:
- Large-scale mock data generation
- Data warehouse table design
- Cloud loading to BigQuery
- SQL-based analytical transformations

---

## Architecture

Mock Data Generation (Python)
        ↓
Google BigQuery (Retail Dataset)
        ↓
Analytical Tables (Query1, Query2, Query3)

**Technologies Used**
- Python (Pandas, NumPy)
- Google BigQuery
- Google Cloud Client Library
- SQL (BigQuery Standard SQL)

---

## Dataset Structure

### Dimension Tables

#### 1. branch_details
- branch_code
- branch_name
- region_id
- operation_start_date
- is_active
- max_capacity
- last_renovation_date

#### 2. staff_records
- staff_id
- branch_code
- join_date
- role_code
- base_salary
- supervisor_id
- resignation_date
- performance_score

#### 3. product_hierarchy
- product_code
- product_name
- category_l1 / l2 / l3
- unit_cost
- unit_price
- supplier_id
- minimum_stock
- is_perishable

---

### Fact Tables

#### 4. inventory_movements
Tracks stock movement:
- IN, OUT, ADJ, RTN, EXP
- batch tracking
- expiry date
- historical unit cost

#### 5. sales_transactions
- transaction header
- payment method
- staff & branch reference
- loyalty points

#### 6. sales_line_items
- product-level transaction details
- quantity
- discount
- total_line_amount

---

## Data Volume (Default)

| Table | Rows |
|------|------|
| branch_details | 25 |
| staff_records | 250 |
| product_hierarchy | 1,000 |
| inventory_movements | 20,000 |
| sales_transactions | 10,000 |
| sales_line_items | 30,000 |

Data includes:
- Realistic Indonesian branch locations
- Random dates (last 1 year)
- Null values simulation
- Perishable product behavior
- Correlated sales totals

---

## BigQuery Dataset

Project: `citric-bee-460614-c9`  
Dataset: `retail`

Tables created:
- branch_details
- staff_records
- product_hierarchy
- inventory_movements
- sales_transactions
- sales_line_items


---

## Analytical Transformations

### Query1 – Staff Sales Performance

Creates table: `retail.Query1`

Metrics:
- Total transactions per staff
- Total sales amount
- Average transaction value
- Performance score
- Branch information

**Use Case**
Sales productivity and staff performance analysis.

---

### Query2 – Inventory Turnover (Last 3 Months)

Creates table: `retail.Query2`

Metrics:
- Total incoming stock
- Total outgoing stock
- Current stock level
- Expired quantity
- Inventory turnover rate

**Use Case**
Stock efficiency and overstock/expiry risk monitoring.

---

### Query3 – Market Basket Analysis

Creates table: `retail.Query3`

Logic:
- Finds product pairs purchased together
- Minimum co-occurrence: 3 transactions
- Returns product names and categories

**Use Case**
- Cross-selling strategy
- Product bundling
- Promotion planning

---

## How to Run

### 1. Install Dependencies

```bash
pip install pandas numpy google-cloud-bigquery
```
### 2. Set Google Credentials
```
set GOOGLE_APPLICATION_CREDENTIALS=path\to\service-account.json
```

### 3. Generate and Load Mock Data
```
python mockdata.py
```

### 4. Run All Query
```
python query1.py
python query2.py
python query3.py
```

#### Author
M. Sidqy Dhiaulhaq
Data Engineer | BigQuery | SQL | Python | Data Warehouse