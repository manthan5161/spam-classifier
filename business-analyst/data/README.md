# Data dictionary and provenance

`customers.csv` is a **synthetic** dataset created for this portfolio project; it is not copied from a company, public source, or customer database. The fixed seed in `scripts/generate_synthetic_data.py` makes the file reproducible.

## Observation frame

The fictional business is a subscription provider. Each row represents one account active on **2026-07-01**. `Churned_Q3 = 1` means the account canceled between 2026-07-01 and 2026-09-30. The resulting churn-rate denominator is the full set of accounts active at quarter start. Contract, fee, support-ticket, autopay, and add-on fields represent the account's observed state before the Q3 outcome.

| Column | Definition |
| --- | --- |
| `Customer_ID` | Synthetic stable account key. |
| `Signup_Date` | Synthetic subscription start date. |
| `Tenure_Months_At_Q3_Start` | Whole months from signup to 2026-07-01. |
| `Contract_Type` | Month-to-month, Annual, or Two-year plan. |
| `Service_Tier` | Basic, Plus, or Premium tier. |
| `Monthly_Fee` | Last monthly fee before Q3, in fictional dollars. |
| `AutoPay_Enabled` | Whether automatic payment was enabled at Q3 start. |
| `Support_Tickets_Last_90_Days` | Support tickets recorded in the 90 days before Q3. |
| `Payment_Method` | Synthetic payment-method category. |
| `Add_Ons_Count` | Number of optional subscription add-ons. |
| `Churned_Q3` | 1 if the account canceled during Q3, otherwise 0. |
| `Cancellation_Date` | Synthetic cancellation date; blank for retained accounts. |
| `Exit_Reason` | Synthetic coded reason for canceled accounts; blank otherwise. |

The generation rules intentionally introduce relationships between selected attributes and churn so learners can practice segmentation. These relationships are authored into the sample; they are not independent evidence about real customers.
