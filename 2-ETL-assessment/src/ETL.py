import pandas as pd
from rapidfuzz import process, fuzz

# CONFIG
path_city = r"C:\Users\Sidqy\OneDrive\Documents\ENV\DE\Data-Engineer-Assessment\2-ETL-assessment\data\City Indonesia.xlsx"
asset_path = r"C:\Users\Sidqy\OneDrive\Documents\ENV\DE\Data-Engineer-Assessment\2-ETL-assessment\data\Assessment Data Asset Dummy.xlsx"
output_path = r"C:\Users\Sidqy\OneDrive\Documents\ENV\DE\Data-Engineer-Assessment\2-ETL-assessment\data"
logs_path = r"C:\Users\Sidqy\OneDrive\Documents\ENV\DE\Data-Engineer-Assessment\2-ETL-assessment\logs"
# 1. EXTRACT
print("Reading files...")

city_df = pd.read_excel(path_city)
asset_df = pd.read_excel(asset_path)

print("City rows:", len(city_df))
print("Asset rows:", len(asset_df))


# 2. DATA VALIDATION - Required Fields
print("Validating required fields...")

errors_list = []

required_cols = ["Funcloc", "Alamat4"]

for col in required_cols:
    missing_rows = asset_df[asset_df[col].isnull()]
    for idx in missing_rows.index:
        errors_list.append({
            "row": idx,
            "column": col,
            "error": "Missing required value"
        })


# 3. STANDARDIZATION - City Key Normalization
print("Standardizing city names...")

# Master city: remove Kabupaten/Kota
city_df["city_key"] = (
    city_df["City"]
    .astype(str)
    .str.upper()
    .str.replace("KABUPATEN ", "", regex=False)
    .str.replace("KOTA ", "", regex=False)
    .str.strip()
)

# Asset alamat4
asset_df["city_key"] = (
    asset_df["Alamat4"]
    .astype(str)
    .str.upper()
    .str.strip()
)


# 4. FUZZY MATCHING
print("Performing fuzzy matching...")

master_cities = city_df["city_key"].dropna().unique().tolist()

def match_city(value):
    if pd.isna(value) or value == "":
        return None
    match = process.extractOne(value, master_cities, scorer=fuzz.token_sort_ratio)
    if match and match[1] >= 85:
        return match[0]
    return None

asset_df["city_matched"] = asset_df["city_key"].apply(match_city)


# Log unmatched cities
invalid_city = asset_df[asset_df["city_matched"].isnull()]
invalid_city.to_excel(f"{logs_path}/invalid_city.xlsx", index=False)

print("Unmatched city count:", len(invalid_city))


# 5. REFERENTIAL INTEGRITY (Join Master)
print("Joining with master data...")

asset_df = asset_df.merge(
    city_df[["city_key", "City", "CityCode", "RegionalCode"]],
    left_on="city_matched",
    right_on="city_key",
    how="left"
)



# 6. ERROR HANDLING - Missing CityCode
asset_df["CityCode"] = asset_df["CityCode"].astype("string")
asset_df["RegionalCode"] = asset_df["RegionalCode"].astype("string")

error_city = asset_df[asset_df["CityCode"].isnull()]

if len(error_city) > 0:
    error_city.to_excel(f"{logs_path}/error_log.xlsx", index=False)

print("Records with missing city mapping:", len(error_city))


# Keep only valid records for transformation
valid_df = asset_df.dropna(subset=["CityCode", "RegionalCode"]).copy()



#7. Validation for Numeric Range
if "asset_value" in asset_df.columns:
    invalid_numeric = asset_df[asset_df["asset_value"] <= 0]

    for idx in invalid_numeric.index:
        errors_list.append({
            "row": idx,
            "column": "asset_value",
            "error": "Value must be > 0"
        })


# 8. TRANSFORMATION
print("Transforming data...")

# Convert Funcloc format
valid_df["Funcloc"] = valid_df["Funcloc"].astype(str)

# Sort for ordering
valid_df = valid_df.sort_values(["CityCode", "Funcloc"])

# Create sequence per city
valid_df["order"] = valid_df.groupby("CityCode").cumcount() + 1

# Format CCC
valid_df["CCC"] = valid_df["order"].astype(int).astype(str).str.zfill(3)

# Create Internal Site ID: AAA-BB-CCC
valid_df["Internal_Site_ID"] = (
    valid_df["CityCode"] + "-" +
    valid_df["RegionalCode"] + "-" +
    valid_df["CCC"]
)


# 8. FINAL COLUMN ORDER
# Requirement:
# - Internal Site ID first
# - Funcloc last
cols = (
    ["Internal_Site_ID"] +
    ["City"] +
    ["Funcloc"]
)

valid_df = valid_df[cols]

# 9. LOAD (Save Output)
print("Saving output...")

valid_df.to_excel(f"{output_path}/Final_Output.xlsx", index=False)

print("ETL Completed Successfully!")
print("Final rows:", len(valid_df))
