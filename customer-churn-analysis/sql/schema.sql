-- Schema for the synthetic Q3 2026 customer churn case study.
CREATE TABLE customers (
    Customer_ID TEXT PRIMARY KEY,
    Signup_Date TEXT NOT NULL,
    Tenure_Months_At_Q3_Start INTEGER NOT NULL CHECK (Tenure_Months_At_Q3_Start >= 0),
    Contract_Type TEXT NOT NULL CHECK (Contract_Type IN ('Month-to-month', 'Annual', 'Two-year')),
    Service_Tier TEXT NOT NULL CHECK (Service_Tier IN ('Basic', 'Plus', 'Premium')),
    Monthly_Fee REAL NOT NULL CHECK (Monthly_Fee >= 0),
    AutoPay_Enabled TEXT NOT NULL CHECK (AutoPay_Enabled IN ('Yes', 'No')),
    Support_Tickets_Last_90_Days INTEGER NOT NULL CHECK (Support_Tickets_Last_90_Days >= 0),
    Payment_Method TEXT NOT NULL,
    Add_Ons_Count INTEGER NOT NULL CHECK (Add_Ons_Count >= 0),
    Churned_Q3 INTEGER NOT NULL CHECK (Churned_Q3 IN (0, 1)),
    Cancellation_Date TEXT,
    Exit_Reason TEXT,
    CHECK ((Churned_Q3 = 0 AND Cancellation_Date IS NULL AND Exit_Reason IS NULL)
        OR (Churned_Q3 = 1 AND Cancellation_Date IS NOT NULL AND Exit_Reason IS NOT NULL))
);

CREATE INDEX idx_customers_contract ON customers (Contract_Type);
CREATE INDEX idx_customers_tenure ON customers (Tenure_Months_At_Q3_Start);
CREATE INDEX idx_customers_churned ON customers (Churned_Q3);
