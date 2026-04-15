# 📊 Multi-Source Data Pipeline for Sales Standardization

## 📌 Overview

This project implements an end-to-end data pipeline to ingest, clean, standardize, and aggregate sales data from multiple B2B vendors with inconsistent schemas and formats.

The pipeline processes data from:

* Blinkit
* Zepto
* Nykaa
* Myntra

and produces a unified **daily sales dataset** for analytics.

---

## 🏗️ Project Structure

```
data-engineer-task/
│
├── data/
│   ├── raw/              # Input vendor CSV files
│
├── src/
│   ├── ingest.py         # Data ingestion logic
│   ├── process.py        # Cleaning & transformation logic
│   ├── mappings.py       # Column mapping definitions
│   ├── main.py           # Pipeline entry point
│
├── output/
│   └── final_sales.csv   # Final aggregated dataset
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Pipeline Workflow

### 1️⃣ Ingestion

* Loads data from multiple CSV sources
* Adds a `data_source` column to track vendor origin

---

### 2️⃣ Processing

#### 🔹 Schema Standardization

Each vendor provides data with different column names.
A mapping-based approach is used to standardize fields:

| Standard | Blinkit  | Zepto                   | Nykaa     | Myntra             |
| -------- | -------- | ----------------------- | --------- | ------------------ |
| sku      | item_id  | SKU Number              | SKU Code  | style_id           |
| units    | qty_sold | Sales (Qty) - Units     | Total Qty | sales              |
| revenue  | mrp      | Gross Merchandise Value | computed  | mrp_revenue        |
| date     | date     | Date                    | date      | order_created_date |

---

#### 🔹 Data Cleaning & Validation

* Standardized date formats using `pandas`
* Converted numeric fields (`units`, `revenue`)
* Removed invalid records (missing `date` or `sku`)
* Filled missing numeric values with 0
* Filtered out negative values

---

#### 🔹 Business Logic

* Nykaa dataset does not provide total revenue directly
* Revenue is computed as:

```
revenue = Selling Price × Total Qty
```

---

### 3️⃣ Aggregation

Data is grouped to generate daily sales:

```
(date, product_identifier(sku), data_source)
→ total_units, total_revenue
```

---

### 4️⃣ Output

Final dataset schema:

| Column                  | Description               |
| ----------------------- | ------------------------- |
| date                    | Transaction date          |
| product_identifier(sku) | Unique product identifier |
| total_units             | Total units sold          |
| total_revenue           | Total revenue             |
| data_source             | Vendor name               |

Output file:

```
output/final_sales.csv
```

---

## ▶️ How to Run

### 1. Create virtual environment

```
python -m venv venv
```

### 2. Activate environment

**Windows (PowerShell):**

```
venv\Scripts\activate
```

**Windows (CMD):**

```
venv\Scripts\activate.bat
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

### 4. Run pipeline

```
python src/main.py
```

---

## 📊 Sample Output

| date       | product_identifier(sku) | total_units | total_revenue | data_source |
| ---------- | ----------------------- | ----------- | ------------- | ----------- |
| 2026-01-01 | 10197348                | 25          | 12500         | blinkit     |

---

## 🧠 Key Highlights

* Mapping-based schema normalization for heterogeneous data sources
* Modular pipeline design (ingestion, processing, aggregation)
* Data validation and cleaning for real-world inconsistencies
* Scalable design for onboarding new vendors
* Business logic integration for derived metrics

---

## ⚠️ Assumptions

* Missing units or revenue are treated as 0
* Records with missing `date` or `sku` are removed
* Negative values are considered invalid and filtered out
* Column mappings are predefined per vendor
* Nykaa revenue is derived from price × quantity

---

## ⚡ Challenges & Solutions

### 🔸 Schema Inconsistency

Different vendors used different column names
→ Solved using mapping-based standardization

### 🔸 Missing & Invalid Data

Handled using type conversion, filtering, and default values

### 🔸 Derived Metrics

Revenue not directly available for Nykaa
→ Computed using business logic

---

## 🚀 Future Improvements

* Add logging for pipeline monitoring
* Use configuration files for dynamic source handling
* Integrate with cloud storage (AWS S3)
* Schedule pipeline using Airflow
* Add automated data validation checks

---

## 🏆 Conclusion

This pipeline successfully:

* Ingests multi-source vendor data
* Cleans and standardizes inconsistent schemas
* Applies business logic transformations
* Produces a unified analytics-ready dataset

---
