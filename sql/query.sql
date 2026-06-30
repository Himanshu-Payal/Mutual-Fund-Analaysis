-- Top 5 Funds by AUM
SELECT * FROM fact_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- Average NAV per Month
SELECT
    strftime('%Y-%m', date) AS month,
    AVG(nav)
FROM fact_nav
GROUP BY month;

-- SIP Inflow YOY growth
SELECT
    strftime('%Y', transaction_date) AS year,
    SUM(amount_inr) AS total_sip_INR
FROM fact_transactions
WHERE transaction_type = 'SIP'
GROUP BY year
ORDER BY year;

--  Transaction By state
SELECT
    state,
    COUNT(*) AS total_transactions
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;

-- Fund with expense ratio
SELECT
  scheme_name,
  expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1;

-- TOP 10 Funds by 5year return
SELECT
    scheme_name,
    return_5yr
FROM fact_performance
ORDER BY return_5yr DESC
LIMIT 10;