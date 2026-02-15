import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from google.cloud import bigquery
import random
import string
import os
# CONFIG
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"C:\Users\Sidqy\OneDrive\Documents\ENV\DE\data-engineer-toolkit\airflow\dags\citric-bee-460614-c9-0d91bc91fc58.json"
project_id = "citric-bee-460614-c9"
dataset_id = "retail"

client = bigquery.Client(project=project_id)

# UTILITIES
def random_string(prefix, length=6):
    return prefix + ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))

def random_date(start_date, end_date):
    delta = end_date - start_date
    return start_date + timedelta(days=random.randint(0, delta.days))

def introduce_nulls(series, pct=0.05):
    mask = np.random.rand(len(series)) < pct
    series.loc[mask] = None
    return series

def load_to_bq(df, table_name):
    table_id = f"{project_id}.{dataset_id}.{table_name}"
    job_config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
    job = client.load_table_from_dataframe(df, table_id, job_config=job_config)
    job.result()
    print(f"Loaded {table_name}: {job.state}")

# 1. BRANCHES
def generate_branches(n=25):
    start = datetime(2015, 1, 1)
    end = datetime(2024, 12, 31)

    branch_locations = [
        ("Medan", "Sumatera Utara", 1),
        ("Padang", "Sumatera Barat", 1),
        ("Palembang", "Sumatera Selatan", 1),
        ("Pekanbaru", "Riau", 1),
        ("Lampung", "Lampung", 1),

        ("Jakarta Selatan", "DKI Jakarta", 2),
        ("Jakarta Barat", "DKI Jakarta", 2),
        ("Jakarta Timur", "DKI Jakarta", 2),
        ("Tangerang", "Banten", 2),
        ("Bekasi", "Jawa Barat", 2),

        ("Bandung", "Jawa Barat", 3),
        ("Semarang", "Jawa Tengah", 3),
        ("Yogyakarta", "DI Yogyakarta", 3),
        ("Surabaya", "Jawa Timur", 3),
        ("Malang", "Jawa Timur", 3),

        ("Balikpapan", "Kalimantan Timur", 4),
        ("Samarinda", "Kalimantan Timur", 4),
        ("Banjarmasin", "Kalimantan Selatan", 4),
        ("Pontianak", "Kalimantan Barat", 4),
        ("Palangkaraya", "Kalimantan Tengah", 4),

        ("Makassar", "Sulawesi Selatan", 5),
        ("Manado", "Sulawesi Utara", 5),
        ("Denpasar", "Bali", 5),
        ("Mataram", "NTB", 5),
        ("Jayapura", "Papua", 5),
    ]

    data = []

    for i in range(min(n, len(branch_locations))):
        city, province, region_id = branch_locations[i]

        branch_code = f"B{i+1:03d}"
        op_date = random_date(start, end)
        renovation_date = op_date + timedelta(days=random.randint(300, 2000))
        is_active = random.random() < 0.9

        branch_name = f"{city} - {province}"

        data.append([
            branch_code,
            branch_name,
            region_id,
            op_date.date(),
            is_active,
            random.randint(500, 5000),
            renovation_date.date()
        ])

    df = pd.DataFrame(data, columns=[
        "branch_code",
        "branch_name",
        "region_id",
        "operation_start_date",
        "is_active",
        "max_capacity",
        "last_renovation_date"
    ])

    df["last_renovation_date"] = introduce_nulls(df["last_renovation_date"])
    return df


# 2. STAFF
def generate_staff(branch_df, n=250):
    roles_salary = {
        "MGR": 12000000,
        "SUP": 8000000,
        "CAS": 5000000,
        "STK": 4500000,
        "SAL": 5500000
    }

    branch_codes = branch_df["branch_code"].tolist()
    data = []
    staff_ids = []

    for i in range(n):
        staff_id = f"S{i+1:05d}"
        staff_ids.append(staff_id)

        branch = random.choice(branch_codes)
        role = random.choice(list(roles_salary.keys()))
        base_salary = roles_salary[role] * random.uniform(0.9, 1.2)

        join_date = random_date(datetime(2016,1,1), datetime(2024,12,31))

        active = random.random() < 0.85
        resignation_date = None
        if not active:
            resignation_date = random_date(join_date, datetime(2025,1,1)).date()

        supervisor = None if role == "MGR" else random.choice(staff_ids[:-1]) if staff_ids[:-1] else None

        data.append([
            staff_id,
            branch,
            join_date.date(),
            role,
            round(base_salary, 2),
            supervisor,
            resignation_date,
            round(random.uniform(1.0, 5.0), 2)
        ])

    df = pd.DataFrame(data, columns=[
        "staff_id",
        "branch_code",
        "join_date",
        "role_code",
        "base_salary",
        "supervisor_id",
        "resignation_date",
        "performance_score"
    ])

    df["supervisor_id"] = introduce_nulls(df["supervisor_id"])
    return df

# 3. PRODUCTS (Improved for Market Basket Analysis)

def generate_products(n=1000):
    category_map = {
        "Food": {
            "Snacks": ["Chips", "Biscuits", "Chocolate"],
            "Dairy": ["Milk", "Cheese", "Yogurt"],
            "Instant": ["Noodles", "Soup", "Sauce"]
        },
        "Beverage": {
            "Soft Drink": ["Cola", "Juice", "Tea"],
            "Coffee": ["Ground Coffee", "Instant Coffee"],
            "Water": ["Mineral Water"]
        },
        "Household": {
            "Cleaning": ["Detergent", "Dish Soap", "Floor Cleaner"]
        },
        "Personal Care": {
            "Hygiene": ["Shampoo", "Soap", "Toothpaste", "Conditioner"]
        }
    }

    popular_products = [
        ("Milk", "Food", "Dairy"),
        ("Bread", "Food", "Snacks"),
        ("Instant Coffee", "Beverage", "Coffee"),
        ("Mineral Water", "Beverage", "Water"),
        ("Noodles", "Food", "Instant"),
        ("Chips", "Food", "Snacks"),
        ("Cola", "Beverage", "Soft Drink"),
        ("Shampoo", "Personal Care", "Hygiene"),
        ("Detergent", "Household", "Cleaning"),
    ]

    data = []

    for i in range(n):
        product_code = f"P{i+1:05d}"
        if i < int(n * 0.7):
            name, cat_l1, cat_l2 = random.choice(popular_products)
            product_name = f"{name} {random.choice(['Small','Medium','Large'])}"
        else:
            cat_l1 = random.choice(list(category_map.keys()))
            cat_l2 = random.choice(list(category_map[cat_l1].keys()))
            cat_l3 = random.choice(category_map[cat_l1][cat_l2])
            product_name = f"{cat_l3} {random.choice(['Premium','Regular','Economy'])}"
        category_l3 = random.choice(["Premium", "Regular", "Economy"])

        base_cost = {
            "Food": (1, 10),
            "Beverage": (1, 8),
            "Household": (5, 25),
            "Personal Care": (5, 30)
        }
        cost = random.uniform(*base_cost[cat_l1])
        price = cost * random.uniform(1.2, 1.6)
        perishable = True if cat_l2 in ["Dairy"] else (random.random() < 0.1)
        data.append([
            product_code,
            product_name,
            cat_l1,
            cat_l2,
            category_l3,
            round(cost, 2),
            round(price, 2),
            random_string("SUP", 4),
            random.randint(20, 200),
            perishable
        ])
    df = pd.DataFrame(data, columns=[
        "product_code",
        "product_name",
        "category_l1",
        "category_l2",
        "category_l3",
        "unit_cost",
        "unit_price",
        "supplier_id",
        "minimum_stock",
        "is_perishable"
    ])
    return df

# 4. INVENTORY
def generate_inventory(products_df, branch_df, n=20000):
    product_codes = products_df["product_code"].tolist()
    branch_codes = branch_df["branch_code"].tolist()
    perishable_map = products_df.set_index("product_code")["is_perishable"].to_dict()
    cost_map = products_df.set_index("product_code")["unit_cost"].to_dict()

    types = ["IN", "OUT", "ADJ", "RTN", "EXP"]
    today = datetime.today()
    start = today - timedelta(days=365)

    data = []

    for i in range(n):
        product = random.choice(product_codes)
        branch = random.choice(branch_codes)
        t_date = random_date(start, today)

        expiry = None
        if perishable_map[product] and random.random() < 0.6:
            expiry = (t_date + timedelta(days=random.randint(5,120))).date()

        data.append([
            i+1,
            product,
            branch,
            random.choice(types),
            random.randint(1,200),
            t_date.date(),
            random_string("BATCH",6),
            expiry,
            round(cost_map[product] * random.uniform(0.95,1.05),2)
        ])

    df = pd.DataFrame(data, columns=[
        "movement_id",
        "product_code",
        "branch_code",
        "transaction_type",
        "quantity",
        "transaction_date",
        "batch_number",
        "expiry_date",
        "unit_cost_at_time"
    ])
    return df

# 5. SALES
def generate_sales(branch_df, staff_df, n=10000):
    branch_codes = branch_df["branch_code"].tolist()
    staff_ids = staff_df["staff_id"].tolist()
    methods = ["CASH", "CARD", "EWALLET"]

    today = datetime.today()
    start = today - timedelta(days=365)

    data = []

    for i in range(n):
        t_date = random_date(start, today)

        data.append([
            f"T{i+1:07d}",
            random.choice(branch_codes),
            t_date,
            random.choice(staff_ids),
            random.choice(methods),
            0.0,
            0.0,
            random.randint(0,100),
            random.randint(0,50),
            random_string("CUST",6)
        ])

    df = pd.DataFrame(data, columns=[
        "transaction_id",
        "branch_code",
        "transaction_date",
        "staff_id",
        "payment_method",
        "total_amount",
        "discount_amount",
        "loyalty_points_earned",
        "loyalty_points_redeemed",
        "customer_id"
    ])
    return df

# 6. SALES LINE ITEMS
def generate_sales_items(sales_df, products_df, n=30000):
    product_codes = products_df["product_code"].tolist()
    price_map = products_df.set_index("product_code")["unit_price"].to_dict()
    transaction_ids = sales_df["transaction_id"].tolist()

    data = []

    for i in range(n):
        txn = random.choice(transaction_ids)
        product = random.choice(product_codes)
        qty = random.randint(1,5)
        price = price_map[product]
        discount_pct = random.uniform(0,0.2)

        total_line = qty * price * (1 - discount_pct)

        data.append([
            txn,
            random.randint(1,10),
            product,
            qty,
            round(price,2),
            round(discount_pct*100,2),
            round(total_line,2)
        ])

    df = pd.DataFrame(data, columns=[
        "transaction_id",
        "line_number",
        "product_code",
        "quantity",
        "unit_price_at_time",
        "discount_percentage",
        "total_line_amount"
    ])

    # Update sales totals
    totals = df.groupby("transaction_id")["total_line_amount"].sum().reset_index()
    sales_df = sales_df.merge(totals, on="transaction_id", how="left")
    sales_df["total_amount"] = sales_df["total_line_amount"]
    sales_df["discount_amount"] = sales_df["total_amount"] * np.random.uniform(0,0.2,len(sales_df))
    sales_df.drop(columns=["total_line_amount"], inplace=True)

    return df, sales_df

# MAIN
def main():
    branch_df = generate_branches()
    staff_df = generate_staff(branch_df)
    product_df = generate_products()
    inventory_df = generate_inventory(product_df, branch_df)
    sales_df = generate_sales(branch_df, staff_df)
    sales_items_df, sales_df = generate_sales_items(sales_df, product_df)

    load_to_bq(branch_df, "branch_details")
    load_to_bq(staff_df, "staff_records")
    load_to_bq(product_df, "product_hierarchy")
    load_to_bq(inventory_df, "inventory_movements")
    load_to_bq(sales_df, "sales_transactions")
    load_to_bq(sales_items_df, "sales_line_items")

if __name__ == "__main__":
    main()
