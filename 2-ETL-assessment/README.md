# ETL Data Quality & Standardization – Asset Location Mapping

## Overview
This project implements an **ETL pipeline** to clean, validate, and standardize asset location data by matching it with a master city reference.

The pipeline focuses on **data quality engineering**, including:
- Required field validation
- Fuzzy matching for city standardization
- Referential integrity checks
- Error logging
- Business key generation

This project demonstrates practical **data validation and transformation logic** for real-world Data Engineering scenarios.

## Architecture

Source Files → Validation → Standardization → Fuzzy Matching → Master Join → Transformation → Output

**Tools Used**
- Python
- Pandas
- RapidFuzz (Fuzzy Matching)
- Excel


## Data Sources

### 1. Master Data
`City Indonesia.xlsx`
Contains:
- City
- CityCode
- RegionalCode

### 2. Transaction Data
`Assessment Data Asset Dummy.xlsx`
Contains:
- Funcloc (Functional Location)
- Alamat4 (City Name)
- Asset information


## ETL Process

### 1. Extract
Reads both Excel files into Pandas DataFrames.


### 2. Data Validation

#### Required Fields
Checks for missing values in:
- `Funcloc`
- `Alamat4`

Missing records are logged for review.


### 3. Standardization

City names are normalized by:
- Converting to uppercase
- Removing prefixes:
  - KABUPATEN
  - KOTA
- Trimming spaces

### 4. Fuzzy Matching

Uses **RapidFuzz** to match asset city names with master city data.

- Algorithm: `token_sort_ratio`
- Threshold: **85% similarity**


### 5. Referential Integrity Check

Asset data is joined with master city data to retrieve:
- City
- CityCode
- RegionalCode


### 6. Numeric Validation
If `asset_value` exists:
- Values must be **greater than 0**
- Invalid values are added to error tracking

### 7. Transformation

#### Sequence Generation
Creates a running order per city:
#### Internal Site ID Format
Business key generated as:
AAA-BB-CCC

Where:
AAA = CityCode
BB = RegionalCode
CCC = Sequence number (001, 002, ...)


---

### 8. Final Output Format

Final columns:
1. Internal_Site_ID
2. City
3. Funcloc
![alt text](image.png)





####Author

M. Sidqy Dhiaulhaq
Data Engineer | Python 