from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="European Bank Churn", layout="wide")
st.title("European Bank Customer Churn Dashboard")
st.caption("Explore why ~20% of customers left and filter by country, activity, or age group.")

base_dir = Path(__file__).parent
data_path = base_dir / "bank_clean.csv"
if not data_path.exists():
    data_path = base_dir / "European_Bank.csv"

df = pd.read_csv(data_path)

if "AgeGroup" not in df.columns:
    df["AgeGroup"] = pd.cut(
        df["Age"],
        bins=[17, 29, 39, 49, 59, 100],
        labels=["18-29", "30-39", "40-49", "50-59", "60+"],
    )

# Sidebar filters
st.sidebar.header("Filters")
countries = sorted(df["Geography"].dropna().unique())
selected_countries = st.sidebar.multiselect("Country", countries, default=countries)

active_choice = st.sidebar.selectbox("Active Member", ["All", "Active (1)", "Inactive (0)"])

age_order = ["18-29", "30-39", "40-49", "50-59", "60+"]
available_ages = [a for a in age_order if a in df["AgeGroup"].astype(str).unique()]
selected_ages = st.sidebar.multiselect("Age Group", available_ages, default=available_ages)

filtered = df[df["Geography"].isin(selected_countries)]
if active_choice == "Active (1)":
    filtered = filtered[filtered["IsActiveMember"] == 1]
elif active_choice == "Inactive (0)":
    filtered = filtered[filtered["IsActiveMember"] == 0]
if selected_ages:
    filtered = filtered[filtered["AgeGroup"].astype(str).isin(selected_ages)]

# KPIs
c1, c2, c3 = st.columns(3)
total_cust = len(filtered)
exited_cust = int(filtered["Exited"].sum()) if total_cust else 0
churn_rate = (filtered["Exited"].mean() * 100) if total_cust else 0.0

c1.metric("Customers", f"{total_cust:,}")
c2.metric("Exited", f"{exited_cust:,}")
c3.metric("Churn Rate", f"{churn_rate:.2f}%")

# Charts
left, right = st.columns(2)
with left:
    st.subheader("Churn Rate (%) by Country")
    geo_churn = filtered.groupby("Geography")["Exited"].mean().mul(100).sort_values(ascending=False)
    st.bar_chart(geo_churn)

with right:
    st.subheader("Churn Rate (%) by Age Group")
    age_churn = (
        filtered.groupby("AgeGroup", observed=False)["Exited"]
        .mean()
        .mul(100)
        .reindex(age_order)
        .dropna()
    )
    st.bar_chart(age_churn)

st.subheader("Churn Rate (%) by Number of Products")
prod_churn = filtered.groupby("NumOfProducts")["Exited"].mean().mul(100)
st.bar_chart(prod_churn)

# Show Tableau screenshot if present
dashboard_img = base_dir / "assets" / "dashboard.png"
if dashboard_img.exists():
    st.subheader("Tableau Dashboard Snapshot")
    st.image(str(dashboard_img), use_container_width=True)

with st.expander("Preview Filtered Data"):
    st.dataframe(filtered.head(50), use_container_width=True)
