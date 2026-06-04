-- Top 5 funds by AUM
SELECT scheme_name, aum_crore
FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- Average NAV
SELECT AVG(nav) AS average_nav
FROM fact_nav;

-- Transactions by state
SELECT state, COUNT(*) AS total_transactions
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;

-- Total investment amount by state
SELECT state, SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;

-- Average Sharpe Ratio
SELECT AVG(sharpe_ratio) AS avg_sharpe
FROM fact_performance;

-- Top 10 funds by Alpha
SELECT scheme_name, alpha
FROM fact_performance
ORDER BY alpha DESC
LIMIT 10;

-- Top 10 funds by Sortino Ratio
SELECT scheme_name, sortino_ratio
FROM fact_performance
ORDER BY sortino_ratio DESC
LIMIT 10;

-- Funds with expense ratio below 1%
SELECT scheme_name, expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1;

-- Risk grade distribution
SELECT risk_grade, COUNT(*) AS total_funds
FROM fact_performance
GROUP BY risk_grade;

-- Transaction type distribution
SELECT transaction_type, COUNT(*) AS total
FROM fact_transactions
GROUP BY transaction_type;