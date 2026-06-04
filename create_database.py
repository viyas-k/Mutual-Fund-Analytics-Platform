from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine

# Create db folder
db_folder = Path("data/db")
db_folder.mkdir(exist_ok=True)

# SQLite database
db_path = db_folder / "bluestock_mf.db"

engine = create_engine(f"sqlite:///{db_path}")

# Load cleaned datasets
fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/processed/02_nav_history.csv")
transactions = pd.read_csv("data/processed/08_investor_transactions.csv")
performance = pd.read_csv("data/processed/07_scheme_performance.csv")

# Store tables
fund_master.to_sql(
    "dim_fund",
    engine,
    if_exists="replace",
    index=False
)

nav_history.to_sql(
    "fact_nav",
    engine,
    if_exists="replace",
    index=False
)

transactions.to_sql(
    "fact_transactions",
    engine,
    if_exists="replace",
    index=False
)

performance.to_sql(
    "fact_performance",
    engine,
    if_exists="replace",
    index=False
)

print("Database created successfully!")
print("Location:", db_path)