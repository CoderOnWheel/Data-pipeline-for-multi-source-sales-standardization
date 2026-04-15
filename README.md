# 📊 Data Pipeline for Multi-Source Sales Data

## 📌 Problem Statement

Build a robust data pipeline to ingest, process, and standardize sales data from multiple B2B vendors with inconsistent formats and schemas, and generate a unified daily sales dataset.

---

# ⚙️ Solution Overview

An end-to-end data pipeline was developed in Python to handle:

* Multi-source data ingestion
* Schema normalization
* Data cleaning and validation
* Aggregation into a standardized format

The pipeline is modular, scalable, and designed to handle heterogeneous vendor data.

---

# 🏗️ Task Requirements Implementation

## 1️⃣ Ingestion

### ✔ Approach

* Developed reusable ingestion scripts using `pandas`

* Loaded data from multiple CSV sources:

  * Blinkit
  * Zepto
  * Nykaa
  * Myntra

* Added a `data_source` column to track origin

### ✔ Code Snippet

```python
def load_data(path, source_name):
    df = pd.read_csv(path)
    df["data_source"] = source_name
    return df
```

---

## 2️⃣ Processing

### 🔹 A. Schema Standardization

Each vendor provided data with different column names.
A mapping-based approach was used to standardize columns into a unified schema:

* `date`
* `sku`
* `units`
* `revenue`

This approach ensures scalability for onboarding new vendors.

---

### 🔹 B. Data Cleaning & Validation

The following transformations were applied:

* Standardized date formats using `pd.to_datetime`
* Converted numeric fields (`units`, `revenue`)
* Removed invalid records (missing `date` or `sku`)
* Handled missing values:

  * Filled numeric fields with 0
* Filtered out negative values

```python
df["date"] = pd.to_datetime(df["date"], errors="coerce", dayfirst=True)
df["units"] = pd.to_numeric(df["units"], errors="coerce")
df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce")

df = df.dropna(subset=["date", "sku"])
df = df.fillna({"units": 0, "revenue": 0})
```

---

### 🔹 C. Business Logic Handling

* Nykaa dataset did not provide total revenue directly
* Revenue was derived using:

```python
revenue = Selling Price × Total Qty
```

---

## 3️⃣ Output

### ✔ Aggregation Logic

Data is grouped to generate daily sales:

```python
df.groupby(["date", "sku", "data_source"]).agg({
    "units": "sum",
    "revenue": "sum"
})
```

---

### ✔ Final Output Schema

| Column        | Description        |
| ------------- | ------------------ |
| date          | Transaction date   |
| sku           | Product identifier |
| total_units   | Total units sold   |
| total_revenue | Total revenue      |
| data_source   | Vendor name        |

---

### ✔ Output File

```bash
output/final_sales.csv
```

---

# 📦 Deliverables

## ✅ 1. Code

* Implemented using Python
* Modular structure:

  * ingestion
  * processing
  * aggregation

---

## ✅ 2. Documentation (This File)

Covers:

* Technical approach
* Data processing logic
* Assumptions
* Challenges

---

## ✅ 3. Output File

* Generated final dataset:

```bash
output/final_sales.csv
```

---

# ⚠️ Assumptions

* Missing units or revenue are treated as 0
* Records with missing `date` or `sku` are dropped
* Negative values are considered invalid and removed
* Column mappings are predefined per vendor
* Nykaa revenue is computed from price × quantity

---

# ⚡ Challenges & Solutions

### 🔸 Challenge 1: Schema Inconsistency

* Different vendors used different column names
* Solved using mapping-based standardization

---

### 🔸 Challenge 2: Missing & Invalid Data

* Handled using type conversion, null handling, and filtering

---

### 🔸 Challenge 3: Derived Metrics

* Revenue not available for Nykaa
* Computed using business logic

---

# 🚀 Conclusion

The pipeline successfully:

* Ingests multi-source vendor data
* Cleans and standardizes inconsistent schemas
* Applies business logic transformations
* Produces a unified, analytics-ready dataset

This solution is scalable, modular, and aligned with real-world data engineering practices.

---
