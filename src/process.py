import pandas as pd
from mappings import COLUMN_MAPPINGS

def standardize(df,source):
    mapping = COLUMN_MAPPINGS[source]

    df = df.rename(columns=mapping)

    if source == "nykaa":
        df["revenue"] = df["price"] * df["units"]

    required_cols = ["date", "sku", "units", "revenue", "data_source"]
    df = df[required_cols]

    return df

def clean_data(df):

    #convert data types
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["units"] = pd.to_numeric(df["units"],errors="coerce")
    df["revenue"] = pd.to_numeric(df["revenue"],errors="coerce")

    #Handle missing value
    df= df.dropna(subset = ["date","sku"])
    df = df.fillna({"units":0, "revenue":0})

    #remove negative values
    df = df[df["units"]>=0]
    df = df[df["revenue"]>=0]

    return df

def aggregate(df):
    df = df.groupby(
        ["date", "sku", "data_source"]
    ).agg({
        "units": "sum",
        "revenue": "sum",
    }).reset_index()

    # Rename columns
    df = df.rename(columns={
        "sku": "product_identifier(sku)",
        "units": "total_units",
        "revenue": "total_revenue"
    })

    # Ensure correct column order
    df = df[
        ["date", "product_identifier(sku)", "total_units", "total_revenue", "data_source"]
    ]

    return df


