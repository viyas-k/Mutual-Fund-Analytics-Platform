import pandas as pd
from pathlib import Path

RAW = Path("data/raw")
PROCESSED = Path("data/processed")

PROCESSED.mkdir(exist_ok=True)

# ---------------------------
# NAV HISTORY
# ---------------------------

nav = pd.read_csv(RAW / "02_nav_history.csv")

nav["date"] = pd.to_datetime(nav["date"])

nav = nav.sort_values(["amfi_code", "date"])

nav["nav"] = nav["nav"].ffill()

nav = nav.drop_duplicates()

nav = nav[nav["nav"] > 0]

nav.to_csv(PROCESSED / "02_nav_history.csv", index=False)

print("NAV cleaned")

# ---------------------------
# INVESTOR TRANSACTIONS
# ---------------------------

txn = pd.read_csv(RAW / "08_investor_transactions.csv")

txn["transaction_date"] = pd.to_datetime(
    txn["transaction_date"]
)

txn["transaction_type"] = (
    txn["transaction_type"]
    .str.strip()
    .str.title()
)

txn = txn[txn["amount_inr"] > 0]

txn.to_csv(
    PROCESSED / "08_investor_transactions.csv",
    index=False
)

print("Transactions cleaned")

# ---------------------------
# SCHEME PERFORMANCE
# ---------------------------

perf = pd.read_csv(
    RAW / "07_scheme_performance.csv"
)

numeric_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct"
]

for col in numeric_cols:
    perf[col] = pd.to_numeric(
        perf[col],
        errors="coerce"
    )

perf.to_csv(
    PROCESSED / "07_scheme_performance.csv",
    index=False
)

print("Performance cleaned")

fund = pd.read_csv("data/raw/01_fund_master.csv")

fund.drop_duplicates(inplace=True)

fund["launch_date"] = pd.to_datetime(
    fund["launch_date"],
    errors="coerce"
)

fund.to_csv(
    "data/processed/01_fund_master.csv",
    index=False
)

print("Fund Master cleaned")


aum = pd.read_csv("data/raw/03_aum_by_fund_house.csv")

aum["date"] = pd.to_datetime(
    aum["date"],
    errors="coerce"
)

aum.drop_duplicates(inplace=True)

aum.to_csv(
    "data/processed/03_aum_by_fund_house.csv",
    index=False
)

print("AUM cleaned")

sip = pd.read_csv("data/raw/04_monthly_sip_inflows.csv")

sip.drop_duplicates(inplace=True)

sip.to_csv(
    "data/processed/04_monthly_sip_inflows.csv",
    index=False
)

print("SIP cleaned")

category = pd.read_csv("data/raw/05_category_inflows.csv")

category.drop_duplicates(inplace=True)

category.to_csv(
    "data/processed/05_category_inflows.csv",
    index=False
)

print("Category inflows cleaned")

folio = pd.read_csv("data/raw/06_industry_folio_count.csv")

folio.drop_duplicates(inplace=True)

folio.to_csv(
    "data/processed/06_industry_folio_count.csv",
    index=False
)

print("Folio count cleaned")

portfolio = pd.read_csv(
    "data/raw/09_portfolio_holdings.csv"
)

portfolio.drop_duplicates(inplace=True)

portfolio.to_csv(
    "data/processed/09_portfolio_holdings.csv",
    index=False
)

print("Portfolio cleaned")

benchmark = pd.read_csv(
    "data/raw/10_benchmark_indices.csv"
)

benchmark["date"] = pd.to_datetime(
    benchmark["date"],
    errors="coerce"
)

benchmark.drop_duplicates(inplace=True)

benchmark.to_csv(
    "data/processed/10_benchmark_indices.csv",
    index=False
)

print("Benchmark cleaned")

