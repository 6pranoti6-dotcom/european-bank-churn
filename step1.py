import pandas as pd

df = pd.read_csv("European_Bank.csv")

print("Rows & Columns:", df.shape)
print("Blank cells:\n", df.isna().sum())
print("People who left (%):", round(df["Exited"].mean() * 100, 2))

df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[17, 29, 39, 49, 59, 100],
    labels=["18-29", "30-39", "40-49", "50-59", "60+"],
)

df.to_csv("bank_clean.csv", index=False)
print("Done! Saved bank_clean.csv")
