#!/usr/bin/env python3
"""Regenerate the portfolio project's fictional Q3 2026 customer CSV."""

import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path


SEED = 20261011
N_CUSTOMERS = 1800
QUARTER_START = date(2026, 7, 1)
QUARTER_END = date(2026, 9, 30)
FIELDS = [
    "Customer_ID",
    "Signup_Date",
    "Tenure_Months_At_Q3_Start",
    "Contract_Type",
    "Service_Tier",
    "Monthly_Fee",
    "AutoPay_Enabled",
    "Support_Tickets_Last_90_Days",
    "Payment_Method",
    "Add_Ons_Count",
    "Churned_Q3",
    "Cancellation_Date",
    "Exit_Reason",
]


def weighted_choice(rng, values):
    return rng.choices([value for value, _ in values], weights=[weight for _, weight in values], k=1)[0]


def month_difference(start, end):
    return max(0, (end.year - start.year) * 12 + end.month - start.month - (end.day < start.day))


def generate_rows():
    rng = random.Random(SEED)
    start_date = date(2022, 1, 1)
    last_signup = QUARTER_START - timedelta(days=1)
    signup_span = (last_signup - start_date).days
    contracts = [("Month-to-month", 0.62), ("Annual", 0.26), ("Two-year", 0.12)]
    tiers = [("Basic", 0.46), ("Plus", 0.38), ("Premium", 0.16)]
    tier_fees = {"Basic": (39, 49), "Plus": (69, 79), "Premium": (99, 119)}
    ticket_counts = [(0, 0.45), (1, 0.30), (2, 0.16), (3, 0.07), (4, 0.02)]
    addon_counts = [(0, 0.35), (1, 0.30), (2, 0.20), (3, 0.10), (4, 0.05)]
    payment_methods = [("Credit card", 0.44), ("Debit card", 0.24), ("Bank transfer", 0.20), ("Digital wallet", 0.12)]

    rows = []
    for index in range(1, N_CUSTOMERS + 1):
        signup_date = start_date + timedelta(days=rng.randint(0, signup_span))
        tenure = month_difference(signup_date, QUARTER_START)
        contract = weighted_choice(rng, contracts)
        tier = weighted_choice(rng, tiers)
        fee_low, fee_high = tier_fees[tier]
        monthly_fee = round(rng.uniform(fee_low, fee_high), 2)
        auto_probability = {"Month-to-month": 0.48, "Annual": 0.68, "Two-year": 0.75}[contract]
        autopay = "Yes" if rng.random() < auto_probability else "No"
        tickets = int(rng.choices([count for count, _ in ticket_counts], weights=[weight for _, weight in ticket_counts], k=1)[0])
        payment_method = weighted_choice(rng, payment_methods)
        addons = int(rng.choices([count for count, _ in addon_counts], weights=[weight for _, weight in addon_counts], k=1)[0])

        churn_probability = 0.015
        churn_probability += {"Month-to-month": 0.105, "Annual": 0.045, "Two-year": 0.020}[contract]
        churn_probability += 0.055 if tenure <= 6 else (0.025 if tenure <= 12 else 0.0)
        churn_probability += 0.015 if tickets == 1 else (0.050 if tickets == 2 else (0.100 if tickets >= 3 else 0.0))
        churn_probability += 0.035 if autopay == "No" else 0.0
        churn_probability += 0.015 if monthly_fee >= 100 else 0.0
        churn_probability += 0.015 if addons == 0 else 0.0
        churned = int(rng.random() < min(churn_probability, 0.72))

        cancellation_date = ""
        exit_reason = ""
        if churned:
            day_span = (QUARTER_END - QUARTER_START).days
            cancellation_date = (QUARTER_START + timedelta(days=rng.randint(0, day_span))).isoformat()
            reason_weights = {
                "Price": 0.24 + (0.12 if monthly_fee >= 100 else 0.0),
                "Service issue": 0.18 + (0.15 if tickets >= 2 else 0.0),
                "Competitor": 0.25,
                "Moved": 0.15,
                "Other": 0.18,
            }
            total_weight = sum(reason_weights.values())
            exit_reason = weighted_choice(rng, [(reason, weight / total_weight) for reason, weight in reason_weights.items()])

        rows.append(
            {
                "Customer_ID": f"C{index:05d}",
                "Signup_Date": signup_date.isoformat(),
                "Tenure_Months_At_Q3_Start": tenure,
                "Contract_Type": contract,
                "Service_Tier": tier,
                "Monthly_Fee": monthly_fee,
                "AutoPay_Enabled": autopay,
                "Support_Tickets_Last_90_Days": tickets,
                "Payment_Method": payment_method,
                "Add_Ons_Count": addons,
                "Churned_Q3": churned,
                "Cancellation_Date": cancellation_date,
                "Exit_Reason": exit_reason,
            }
        )
    return rows


def main():
    project_dir = Path(__file__).resolve().parents[1]
    default_path = project_dir / "data" / "customers.csv"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=default_path, help="CSV output path (defaults to data/customers.csv)")
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(generate_rows())
    print(f"Generated {N_CUSTOMERS:,} synthetic accounts at {args.output}")


if __name__ == "__main__":
    main()
