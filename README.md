# Customer churn analysis

I used 5,000 customer records to check whether people who called support more often were also more likely to leave. I ran the comparisons in Python and SQLite and checked how churn varied by subscription plan and payment method too.

[See the results](#results) · [Run the analysis](#reproduce-the-analysis) · [View the output CSV](results/churn_summary.csv)

## Results

**3,005 of 5,000 customers churned (60.1%).** In this dataset, the churn rate was 64.49% for customers with five or more support calls and 55.49% for those with four or fewer. That is a gap of about 9.0 percentage points.

![Churn rates by support-call cohort. 55.49% for 0 to 4 calls and 64.49% for 5 or more.](results/churn-by-support-calls.png)

| Comparison | Cohort | Churned / customers | Churn rate |
| --- | --- | ---: | ---: |
| Subscription type | Basic | 1,185 / 1,967 | 60.24% |
| Subscription type | Standard | 1,222 / 2,020 | 60.50% |
| Subscription type | Premium | 598 / 1,013 | 59.03% |
| Payment method | Credit Card | 1,505 / 2,555 | 58.90% |
| Payment method | Debit Card | 891 / 1,461 | 60.99% |
| Payment method | PayPal | 456 / 739 | 61.71% |
| Payment method | Crypto | 153 / 245 | 62.45% |
| Support calls | 0–4 | 1,354 / 2,440 | 55.49% |
| Support calls | 5 or more | 1,651 / 2,560 | 64.49% |

Churn rates differ by less than 1.5 percentage points across subscription plans. Crypto has the highest observed rate among payment methods and the smallest sample (245 customers). I’d check next whether the gap holds for customers on similar plans who have been with the service for a similar length of time.

## Data and metric

The [supplied CSV](customer-churn-analysis%285%29/data/customer_churn_data.csv) contains one row per customer ID. Fields cover customer attributes, subscription type, monthly charges, tenure, payment method, support calls, usage and a binary churn label. The repository does not document the source, collection period or how the churn label was assigned.

Churn rate is the count of `Churn = Yes` divided by all customers in the cohort. Each comparison groups the same customers in a different way. The analysis is descriptive and evaluates one variable at a time. In particular, the data does not establish whether the support calls took place before the decision to leave.

## Reproduce the analysis

Run this from the repository root with Python 3.10 or later. The script uses the standard library and prints CSV.

```bash
python analysis.py
```

Use `python analysis.py --data /path/to/customer_churn_data.csv` to check a compatible file. The script validates headers and field counts, rejects blank fields, checks unique customer IDs and verifies the churn labels and non-negative support-call counts before loading the analysis fields into an in-memory SQLite table.

The [summary query](customer-churn-analysis%285%29/sql_queries/portfolio_summary.sql) emits group counts, churned counts and percentages. The script checks that each set of cohorts reconciles to the same total customers and churned customers. The [original queries](customer-churn-analysis%285%29/sql_queries/churn_analysis_queries.sql) are included for the subscription and payment breakdowns. Their outputs independently matched the summary for the supplied CSV.

## Project files

| File | Purpose |
| --- | --- |
| [analysis.py](analysis.py) | Validates the dataset and runs the analysis. |
| [Verified results CSV](results/churn_summary.csv) | Checked output for the supplied 5,000 records. |
| [Historical charts](customer-churn-analysis%285%29/images) | Original project visuals retained for reference. Use the checked figures above for this version. |
| [Project notes](PROJECT_NOTES.md) | Development and validation notes. |
