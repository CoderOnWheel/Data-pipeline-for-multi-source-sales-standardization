import pandas as pd

def load_data(path, source_name):
    print(f"loading data from {source_name}...")
    df = pd.read_csv(path)
    df["data_source"] = source_name
    return df