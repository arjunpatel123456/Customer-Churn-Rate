# Customer churn analysis

I looked at 5,000 customer records from a subscription business to see whether people who called support more often were more likely to leave. I also checked whether plan or payment method made a difference. I used Python and SQLite.

[See the results](#what-i-found) · [Run it yourself](#running-it) · [Output CSV](results/churn_summary.csv)

## What I found

3,005 of the 5,000 customers churned, which is 60.1%.

The one group that stood out was customers who contacted support a lot. Those with five or more support calls churned at 64.5%, against 55.5% for those with four or fewer: a gap of about 9 percentage points.

![Churn rates by support-call cohort. 55.49% for 0 to 4 calls and 64.49% for 5 or more.](results/churn-by-support-calls.png)

| Comparison | Group | Churned / customers | Churn rate |
| --- | --- | ---: | ---: |
| Plan | Basic | 1,185 / 1,967 | 60.24% |
| Plan | Standard | 1,222 / 2,020 | 60.50% |
| Plan | Premium | 598 / 1,013 | 59.03% |
| Payment method | Credit card | 1,505 / 2,555 | 58.90% |
| Payment method | Debit card | 891 / 1,461 | 60.99% |
| Payment method | PayPal | 456 / 739 | 61.71% |
| Payment method | Crypto | 153 / 245 | 62.45% |
| Support calls | 0 to 4 | 1,354 / 2,440 | 55.49% |
| Support calls | 5 or more | 1,651 / 2,560 | 64.49% |

The plan someone was on made almost no difference: all three are within 1.5 points of each other. Crypto payers churned most, but they're also the smallest group, so I wouldn't read much into it.

The next thing I'd want to know is whether the support-call gap holds for customers on the same plan with similar tenure. I also can't tell from the data whether the calls happened before people decided to leave.

## The data

The [CSV](customer-churn-analysis%285%29/data/customer_churn_data.csv) has one row per customer: age, gender, location, plan, monthly charge, tenure, payment method, support calls, usage and whether they churned. It doesn't say where the data came from, what period it covers or how churn was decided.

Churn rate here is the number of customers marked `Churn = Yes` divided by everyone in the group. Each comparison looks at one thing at a time, so it shows patterns, not causes.

## Running it

With Python 3.10 or later, from the repository root:

```bash
python analysis.py
```

It needs nothing beyond the standard library. It checks the file first (headers, blank fields, duplicate IDs, churn labels and support-call counts), then runs the queries in an in-memory SQLite database and checks that each set of groups adds up to the same totals. To try another file with the same columns, add `--data path/to/file.csv`.

The [summary query](customer-churn-analysis%285%29/sql_queries/portfolio_summary.sql) produces the table above, and the [original queries](customer-churn-analysis%285%29/sql_queries/churn_analysis_queries.sql) give the same plan and payment figures.

## Files

| File | What it is |
| --- | --- |
| [analysis.py](analysis.py) | Checks the data and runs the analysis |
| [results/churn_summary.csv](results/churn_summary.csv) | The output for these 5,000 records |
| [Older charts](customer-churn-analysis%285%29/images) | From the first version of the project, kept for reference |
| [Project notes](PROJECT_NOTES.md) | How it was built and checked |
