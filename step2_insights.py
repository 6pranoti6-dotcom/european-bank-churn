import pandas as pd

df = pd.read_csv("bank_clean.csv")

cols = ["Geography", "IsActiveMember", "AgeGroup", "NumOfProducts"]

for col in cols:
    summary = (
        df.groupby(col, observed=False)["Exited"]
        .agg(Customers="count", Left="sum", Churn_Pct=lambda s: round(s.mean() * 100, 2))
        .reset_index()
    )
    print(f"\n=== Churn by {col} ===")
    print(summary.to_string(index=False))
