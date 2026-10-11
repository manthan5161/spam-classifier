# Q3 2026 churn review — synthetic case study

## Executive summary

The sample contains **1,800 accounts** active at the start of Q3. **273 canceled** during the quarter, for an observed sample churn rate of **15.2%**. The monthly fees attached to churned accounts total **$18,186**, a simple lost-MRR proxy.

The largest descriptive differences in this generated dataset are associated with contract type, early tenure, recent support contacts, and autopay status. Because the relationships were deliberately built into synthetic data, treat them as practice findings and hypotheses—not evidence about a real customer base.

## Contract segment

| Contract | Accounts | Churned | Churn rate | Monthly fee lost proxy |
| --- | ---: | ---: | ---: | ---: |
| Month-to-month | 1,084 | 197 | 18.2% | $13,321 |
| Annual | 489 | 60 | 12.3% | $3,887 |
| Two-year | 227 | 16 | 7.0% | $978 |

The month-to-month segment has the highest observed churn rate (**18.2%**). It also contains 1,084 accounts, so its scale should be considered alongside its rate.

## Tenure at quarter start

| Tenure band | Accounts | Churned | Churn rate |
| --- | ---: | ---: | ---: |
| 0-6 months | 228 | 48 | 21.1% |
| 7-12 months | 224 | 39 | 17.4% |
| 13-24 months | 390 | 52 | 13.3% |
| 25+ months | 958 | 134 | 14.0% |

The tenure measure is set before the Q3 outcome, which avoids grouping customers by tenure accumulated after the cancellation decision.

## Support and payment signals

- Accounts with 2+ support tickets had **20.4%** churn versus **11.5%** among accounts with no tickets.
- Autopay-enabled accounts had **12.0%** churn; accounts without autopay had **19.2%** (a 7.3 percentage-point difference).

| Autopay | Accounts | Churned | Churn rate |
| --- | ---: | ---: | ---: |
| Yes | 1,004 | 120 | 12.0% |
| No | 796 | 153 | 19.2% |

## Coded exit reasons

| Reason | Cancellations | Share of churned accounts |
| --- | ---: | ---: |
| Price | 69 | 25.3% |
| Service issue | 68 | 24.9% |
| Competitor | 59 | 21.6% |
| Other | 45 | 16.5% |
| Moved | 32 | 11.7% |

Exit reasons are synthetic labels and reflect the dataset's authored scenario. They are included to practice summarizing categorical feedback.

## Recommended business actions

1. **Validate the segments on real data.** Rebuild these definitions with a production extract and confirm that the denominator, cancellation window, and account status are correct.
2. **Test a service-recovery workflow.** For accounts with repeated support contacts, pilot a timely follow-up against a holdout and track incremental retention, contact cost, and customer satisfaction.
3. **Test contract-value messaging.** For eligible month-to-month customers, compare a clear annual-plan value offer with the current experience. Monitor retained margin and discount cost; do not assume switching contract type alone will reduce churn.
4. **Improve reason capture.** Review cancellation-reason coverage and definitions so future analysis can distinguish service, price, competitor, and life-event drivers.

## Measurement plan for a real pilot

Use randomized assignment where practical. Define eligible accounts before outreach, set a fixed follow-up window, and compare churn and contribution margin between treatment and holdout groups. Report sample sizes, confidence intervals, and any differences in eligibility. A simple before/after comparison would not isolate the intervention's effect.

## Limitations

- All customer records and outcomes are synthetic and use a fixed random seed.
- The generator makes churn more likely for certain contract, tenure, ticket, autopay, and add-on values by design.
- Segment rates describe the generated sample only; they cannot establish causality or predict a real business outcome.
- Monthly fee lost is a proxy, not recognized revenue or lifetime value.
- Exit reasons are synthetic coded categories rather than actual customer statements.
