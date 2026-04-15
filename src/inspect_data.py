import pandas as pd
import os

files = {
        "blinkit":"data/raw/01-31-Jan-2026-Blinkit-Sales.csv",
        "zepto": "data/raw/01-31-Jan-2026-Zepto.csv",
        "nykaa":"data/raw/1-31-Jan-Nykaa-online.csv",
        "myntra":"data/raw/myntra-jan26.csv"
}

print("🚀 Starting inspection...\n")

for name, path in files.items():
    print(f"\n🔍 Checking file: {path}")
    
    if not os.path.exists(path):
        print(f"❌ File NOT FOUND: {path}")
        continue
    
    try:
        df = pd.read_csv(path)
        
        print(f"\n✅ {name.upper()} LOADED")
        print("-" * 50)
        
        print("\nColumns:")
        print(df.columns.tolist())
        
        print("\nShape:")
        print(df.shape)
        
    except Exception as e:
        print(f"❌ Error reading {name}: {e}")