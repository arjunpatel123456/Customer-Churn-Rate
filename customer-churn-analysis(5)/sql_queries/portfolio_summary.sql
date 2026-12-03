WITH cohorts AS (
    SELECT 1 AS section, 'Overall' AS comparison, 'All customers' AS cohort, Churn
    FROM customer_data
    UNION ALL
    SELECT 2, 'Subscription type', Subscription_Type, Churn
    FROM customer_data
    UNION ALL
    SELECT 3, 'Payment method', Payment_Method, Churn
    FROM customer_data
    UNION ALL
    SELECT 4, 'Support calls', CASE WHEN Support_Calls <= 4 THEN '0-4' ELSE '5+' END, Churn
    FROM customer_data
)
SELECT
    comparison,
    cohort,
    COUNT(*) AS customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
    100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*) AS churn_pct
FROM cohorts
GROUP BY section, comparison, cohort
ORDER BY section, cohort;
