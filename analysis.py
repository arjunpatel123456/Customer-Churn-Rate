"""Validate the supplied CSV and run the portfolio's SQLite analysis."""

import argparse
import csv
import sqlite3
import sys
from pathlib import Path


PROJECT = Path(__file__).resolve().parent / "customer-churn-analysis(5)"
DEFAULT_DATA = PROJECT / "data" / "customer_churn_data.csv"
QUERIES = PROJECT / "sql_queries"
REQUIRED = {"Customer_ID", "Subscription_Type", "Payment_Method", "Support_Calls", "Churn"}
RESULT_FIELDS = ("comparison", "cohort", "customers", "churned", "churn_pct")


def load_customers(path):
    customers = []
    seen_ids = set()
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        headers = reader.fieldnames or []
        if not REQUIRED.issubset(headers) or len(headers) != len(set(headers)):
            raise ValueError("CSV headers must be unique and contain the required churn fields")

        for row in reader:
            if None in row or any(value is None or not value.strip() for value in row.values()):
                raise ValueError(f"Line {reader.line_num} has missing or extra fields")

            customer_id = row["Customer_ID"].strip()
            if customer_id in seen_ids:
                raise ValueError(f"Line {reader.line_num} repeats customer ID {customer_id}")
            seen_ids.add(customer_id)

            churn = row["Churn"].strip()
            if churn not in ("Yes", "No"):
                raise ValueError(f"Line {reader.line_num} has an invalid Churn label")

            calls = int(row["Support_Calls"])
            if calls < 0:
                raise ValueError(f"Line {reader.line_num} has a negative support-call count")

            customers.append(
                (customer_id, row["Subscription_Type"].strip(), row["Payment_Method"].strip(), calls, churn)
            )
    if not customers:
        raise ValueError("The CSV contains no customers")
    return customers


def analyse(path):
    customers = load_customers(path)
    with sqlite3.connect(":memory:") as db:
        db.execute(
            """CREATE TABLE customer_data (
                Customer_ID TEXT PRIMARY KEY,
                Subscription_Type TEXT NOT NULL,
                Payment_Method TEXT NOT NULL,
                Support_Calls INTEGER NOT NULL,
                Churn TEXT NOT NULL
            )"""
        )
        db.executemany("INSERT INTO customer_data VALUES (?, ?, ?, ?, ?)", customers)
        rows = db.execute((QUERIES / "portfolio_summary.sql").read_text(encoding="utf-8")).fetchall()

    expected = (len(customers), sum(customer[-1] == "Yes" for customer in customers))
    comparisons = ("Overall", "Subscription type", "Payment method", "Support calls")
    for comparison in comparisons:
        groups = [row for row in rows if row[0] == comparison]
        actual = (sum(row[2] for row in groups), sum(row[3] for row in groups))
        if actual != expected:
            raise ValueError(f"{comparison} totals {actual} do not reconcile to {expected}")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA, help="Path to a compatible customer CSV")
    options = parser.parse_args()
    try:
        rows = analyse(options.data)
    except (OSError, ValueError, sqlite3.Error) as error:
        parser.exit(1, f"{error}\n")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(RESULT_FIELDS)
    for comparison, group, customers, churned, rate in rows:
        writer.writerow((comparison, group, customers, churned, f"{rate:.2f}"))


if __name__ == "__main__":
    main()
