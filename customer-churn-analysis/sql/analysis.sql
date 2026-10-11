-- 1. Portfolio KPIs. Churn rate uses all accounts active at Q3 start as the denominator.
SELECT
    COUNT(*) AS customers_at_q3_start,
    SUM(Churned_Q3) AS churned_customers,
    ROUND(100.0 * SUM(Churned_Q3) / COUNT(*), 1) AS q3_churn_rate_pct,
    ROUND(SUM(CASE WHEN Churned_Q3 = 1 THEN Monthly_Fee ELSE 0 END), 2) AS monthly_revenue_lost_proxy
FROM customers;

-- 2. Contract mix and churn. Compare rates and customer counts together before prioritizing a segment.
SELECT
    Contract_Type,
    COUNT(*) AS customers,
    SUM(Churned_Q3) AS churned_customers,
    ROUND(100.0 * SUM(Churned_Q3) / COUNT(*), 1) AS churn_rate_pct,
    ROUND(SUM(CASE WHEN Churned_Q3 = 1 THEN Monthly_Fee ELSE 0 END), 2) AS monthly_revenue_lost_proxy
FROM customers
GROUP BY Contract_Type
ORDER BY CASE Contract_Type WHEN 'Month-to-month' THEN 1 WHEN 'Annual' THEN 2 ELSE 3 END;

-- 3. Tenure at the start of the quarter. This keeps the segment definition before the outcome.
SELECT
    CASE
        WHEN Tenure_Months_At_Q3_Start <= 6 THEN '0-6 months'
        WHEN Tenure_Months_At_Q3_Start <= 12 THEN '7-12 months'
        WHEN Tenure_Months_At_Q3_Start <= 24 THEN '13-24 months'
        ELSE '25+ months'
    END AS tenure_band,
    COUNT(*) AS customers,
    SUM(Churned_Q3) AS churned_customers,
    ROUND(100.0 * SUM(Churned_Q3) / COUNT(*), 1) AS churn_rate_pct
FROM customers
GROUP BY tenure_band
ORDER BY CASE tenure_band WHEN '0-6 months' THEN 1 WHEN '7-12 months' THEN 2 WHEN '13-24 months' THEN 3 ELSE 4 END;

-- 4. Support burden. This is descriptive association, not proof that tickets cause churn.
SELECT
    CASE
        WHEN Support_Tickets_Last_90_Days >= 2 THEN '2+ tickets'
        WHEN Support_Tickets_Last_90_Days = 1 THEN '1 ticket'
        ELSE '0 tickets'
    END AS support_band,
    COUNT(*) AS customers,
    SUM(Churned_Q3) AS churned_customers,
    ROUND(100.0 * SUM(Churned_Q3) / COUNT(*), 1) AS churn_rate_pct
FROM customers
GROUP BY support_band
ORDER BY CASE support_band WHEN '0 tickets' THEN 1 WHEN '1 ticket' THEN 2 ELSE 3 END;

-- 5. Payment setup and churn.
SELECT
    AutoPay_Enabled,
    COUNT(*) AS customers,
    SUM(Churned_Q3) AS churned_customers,
    ROUND(100.0 * SUM(Churned_Q3) / COUNT(*), 1) AS churn_rate_pct
FROM customers
GROUP BY AutoPay_Enabled
ORDER BY AutoPay_Enabled DESC;

-- 6. Coded cancellation reasons among churned customers only.
SELECT
    Exit_Reason,
    COUNT(*) AS cancellations,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM customers WHERE Churned_Q3 = 1), 1) AS share_of_churn_pct
FROM customers
WHERE Churned_Q3 = 1
GROUP BY Exit_Reason
ORDER BY cancellations DESC;
