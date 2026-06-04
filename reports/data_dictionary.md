# Data Dictionary

## 01_fund_master.csv

| Column | Description |
|----------|------------|
| amfi_code | Unique AMFI Scheme Code |
| fund_house | Fund House Name |
| scheme_name | Scheme Name |
| category | Fund Category |
| sub_category | Sub Category |
| plan | Direct or Regular |
| launch_date | Launch Date |
| benchmark | Benchmark Index |

---

## 02_nav_history.csv

| Column | Description |
|----------|------------|
| amfi_code | Scheme Code |
| date | NAV Date |
| nav | Net Asset Value |

---

## 03_aum_by_fund_house.csv

| Column | Description |
|----------|------------|
| fund_house | Fund House |
| aum_crore | Assets Under Management (₹ Crore) |

---

## 04_monthly_sip_inflows.csv

| Column | Description |
|----------|------------|
| month | Month |
| sip_inflow_crore | SIP Inflow (₹ Crore) |

---

## 05_category_inflows.csv

| Column | Description |
|----------|------------|
| category | Fund Category |
| inflow_crore | Net Inflow (₹ Crore) |

---

## 06_industry_folio_count.csv

| Column | Description |
|----------|------------|
| date | Date |
| folio_count | Number of Folios |

---

## 07_scheme_performance.csv

| Column | Description |
|----------|------------|
| return_1yr_pct | 1 Year Return |
| return_3yr_pct | 3 Year Return |
| return_5yr_pct | 5 Year Return |
| alpha | Alpha |
| beta | Beta |
| sharpe_ratio | Sharpe Ratio |
| sortino_ratio | Sortino Ratio |
| max_drawdown_pct | Maximum Drawdown |

---

## 08_investor_transactions.csv

| Column | Description |
|----------|------------|
| investor_id | Investor Identifier |
| transaction_date | Transaction Date |
| transaction_type | SIP / Lumpsum / Redemption |
| amount_inr | Transaction Amount |
| state | State |
| city | City |
| city_tier | Tier Classification |
| kyc_status | KYC Status |

---

## 09_portfolio_holdings.csv

| Column | Description |
|----------|------------|
| stock_name | Stock Name |
| sector | Sector |
| weight_pct | Portfolio Weight |

---

## 10_benchmark_indices.csv

| Column | Description |
|----------|------------|
| date | Trading Date |
| index_name | Benchmark Index |
| close_value | Closing Value |