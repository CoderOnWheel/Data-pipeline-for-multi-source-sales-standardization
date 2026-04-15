from ingest import load_data
from process import standardize, clean_data, aggregate
import pandas as pd

def run_pipeline():
    print("🚀 Pipeline started...")

    sources = {
        "blinkit": "data/raw/01-31-Jan-2026-Blinkit-Sales.csv",
        "zepto": "data/raw/01-31-Jan-2026-Zepto.csv",
        "nykaa": "data/raw/1-31-Jan-Nykaa-online.csv",
        "myntra": "data/raw/myntra-jan26.csv"
    }

    all_dfs = []

    for source, path in sources.items():
        print(f"\n🔄 Processing {source}...")

        df = load_data(path, source)
        df = standardize(df, source)
        df = clean_data(df)

        print(f"✅ {source} processed: {len(df)} rows")

        all_dfs.append(df)

    final_df = pd.concat(all_dfs)
    final_df = aggregate(final_df)

    final_df.to_csv("output/final_sales.csv", index=False)

    print("\n🎉 Pipeline completed successfully!")
    print(final_df.head())


if __name__ == "__main__":
    run_pipeline()