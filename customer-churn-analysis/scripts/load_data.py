#!/usr/bin/env python3
"""Load the included CSV into a new local SQLite database."""
import argparse
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = [
    "Customer_ID", "Signup_Date", "Tenure_Months_At_Q3_Start", "Contract_Type",
    "Service_Tier", "Monthly_Fee", "AutoPay_Enabled", "Support_Tickets_Last_90_Days",
    "Payment_Method", "Add_Ons_Count", "Churned_Q3", "Cancellation_Date", "Exit_Reason",
]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=ROOT / "churn_analysis.db", help="new SQLite file path")
    args = parser.parse_args()
    db_path = args.db.resolve()
    if db_path.exists():
        raise SystemExit(f"Database already exists: {db_path}\nChoose a different --db path to avoid overwriting it.")
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with (ROOT / "data" / "customers.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    with sqlite3.connect(db_path) as connection:
        connection.executescript((ROOT / "sql" / "schema.sql").read_text(encoding="utf-8"))
        values = []
        for row in rows:
            values.append((
                row["Customer_ID"], row["Signup_Date"], int(row["Tenure_Months_At_Q3_Start"]),
                row["Contract_Type"], row["Service_Tier"], float(row["Monthly_Fee"]),
                row["AutoPay_Enabled"], int(row["Support_Tickets_Last_90_Days"]),
                row["Payment_Method"], int(row["Add_Ons_Count"]), int(row["Churned_Q3"]),
                row["Cancellation_Date"] or None, row["Exit_Reason"] or None,
            ))
        placeholders = ",".join("?" for _ in FIELDS)
        connection.executemany(f"INSERT INTO customers VALUES ({placeholders})", values)
    print(f"Loaded {len(rows):,} records into {db_path}")

if __name__ == "__main__":
    main()
