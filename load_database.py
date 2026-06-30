import os
import pandas as pd
from sqlalchemy import create_engine

# Create database folder if it doesn't exist
os.makedirs("database", exist_ok=True)

# SQLite database
engine = create_engine("sqlite:///database/bluestock_mf.db")

# List of cleaned CSV files
files = {
    "fact_nav": "data/processed/nav_history_clean.csv",
    "fact_transactions": "data/processed/investor_transactions_clean.csv",
    "fact_performance": "data/processed/scheme_performance_clean.csv"
}

for table_name, file_path in files.items():

    if not os.path.exists(file_path):
        print(f"❌ File not found: {file_path}")
        continue

    df = pd.read_csv(file_path)

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",
        index=False
    )

    print(f"✅ {table_name}: {len(df)} rows loaded.")

print("\n🎉 All datasets loaded successfully!")
print("Database created at: database/bluestock_mf.db")