import os
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="ConnectTel | Churn Dashboard", page_icon="📊", layout="wide")

# Uses the CSV already in your project folder. If you move this file,
# keep it beside the "data" folder or update CSV_PATH below.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "data", "Telco-Customer-Churn.csv")

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip()
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"].astype(str).str.strip(), errors="coerce").fillna(0)
    df["tenure"] = pd.to_numeric(df["tenure"], errors="coerce").fillna(0)
    df["MonthlyCharges"] = pd.to_numeric(df["MonthlyCharges"], errors="coerce").fillna(0)
    df["Churn"] = df["Churn"].astype(str).str.strip()
    df["SeniorCitizenStatus"] = df["SeniorCitizen"].map({0: "No", 1: "Yes"}).fillna("Unknown")
    df["Tenure Group"] = pd.cut(
        df["tenure"], bins=[-1, 12, 24, 48, 72],
        labels=["0–12 months", "13–24 months", "25–48 months", "49–72 months"]
    )
    return df

if not os.path.exists(CSV_PATH):
    st.error("Could not find the dataset. Put this dashboard file in your customer_churn_prediction folder, beside the data folder.")
    st.code(CSV_PATH)
    st.stop()

df = load_data(CSV_PATH)

st.title("ConnectTel | Customer Churn Analysis")
st.caption("Customer churn patterns and retention opportunities")

with st.sidebar:
    st.header("Dashboard Filters")
    contracts = st.multiselect("Contract", sorted(df["Contract"].dropna().unique()), default=sorted(df["Contract"].dropna().unique()))
    internet = st.multiselect("Internet Service", sorted(df["InternetService"].dropna().unique()), default=sorted(df["InternetService"].dropna().unique()))
    gender = st.multiselect("Gender", sorted(df["gender"].dropna().unique()), default=sorted(df["gender"].dropna().unique()))
    tenure_groups = st.multiselect("Tenure Group", list(df["Tenure Group"].cat.categories), default=list(df["Tenure Group"].cat.categories))

filtered = df[
    df["Contract"].isin(contracts) &
    df["InternetService"].isin(internet) &
    df["gender"].isin(gender) &
    df["Tenure Group"].isin(tenure_groups)
].copy()

total = len(filtered)
churned = int((filtered["Churn"] == "Yes").sum())
rate = churned / total if total else 0
retained = total - churned

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Customers", f"{total:,}")
c2.metric("Churned Customers", f"{churned:,}")
c3.metric("Churn Rate", f"{rate:.2%}")
c4.metric("Retained Customers", f"{retained:,}")

st.divider()
left, right = st.columns(2)

with left:
    contract = filtered.groupby("Contract", observed=False)["Churn"].apply(lambda s: (s == "Yes").mean()).reset_index(name="Churn Rate")
    fig = px.bar(contract, x="Contract", y="Churn Rate", text=contract["Churn Rate"].map(lambda x: f"{x:.1%}"), title="Churn Rate by Contract", labels={"Churn Rate":"Churn Rate"})
    fig.update_yaxes(tickformat=".0%")
    st.plotly_chart(fig, use_container_width=True)

with right:
    payment = filtered.groupby("PaymentMethod")["Churn"].apply(lambda s: (s == "Yes").mean()).reset_index(name="Churn Rate").sort_values("Churn Rate", ascending=True)
    fig = px.bar(payment, x="Churn Rate", y="PaymentMethod", orientation="h", text=payment["Churn Rate"].map(lambda x: f"{x:.1%}"), title="Churn Rate by Payment Method")
    fig.update_xaxes(tickformat=".0%")
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    internet_rate = filtered.groupby("InternetService")["Churn"].apply(lambda s: (s == "Yes").mean()).reset_index(name="Churn Rate")
    fig = px.bar(internet_rate, x="InternetService", y="Churn Rate", text=internet_rate["Churn Rate"].map(lambda x: f"{x:.1%}"), title="Churn Rate by Internet Service")
    fig.update_yaxes(tickformat=".0%")
    st.plotly_chart(fig, use_container_width=True)

with right:
    security = filtered.groupby("OnlineSecurity")["Churn"].apply(lambda s: (s == "Yes").mean()).reset_index(name="Churn Rate")
    fig = px.bar(security, x="OnlineSecurity", y="Churn Rate", text=security["Churn Rate"].map(lambda x: f"{x:.1%}"), title="Churn Rate by Online Security")
    fig.update_yaxes(tickformat=".0%")
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    support = filtered.groupby("TechSupport")["Churn"].apply(lambda s: (s == "Yes").mean()).reset_index(name="Churn Rate")
    fig = px.bar(support, x="TechSupport", y="Churn Rate", text=support["Churn Rate"].map(lambda x: f"{x:.1%}"), title="Churn Rate by Tech Support")
    fig.update_yaxes(tickformat=".0%")
    st.plotly_chart(fig, use_container_width=True)

with right:
    tenure = filtered.groupby("Churn")["tenure"].mean().reset_index(name="Average Tenure")
    fig = px.bar(tenure, x="Churn", y="Average Tenure", text="Average Tenure", title="Average Tenure: Churned vs Retained")
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    senior = filtered.groupby("SeniorCitizenStatus")["Churn"].apply(lambda s: (s == "Yes").mean()).reset_index(name="Churn Rate")
    fig = px.bar(senior, x="SeniorCitizenStatus", y="Churn Rate", text=senior["Churn Rate"].map(lambda x: f"{x:.1%}"), title="Churn by Senior Citizen Status")
    fig.update_yaxes(tickformat=".0%")
    st.plotly_chart(fig, use_container_width=True)

with right:
    dependents = filtered.groupby("Dependents")["Churn"].apply(lambda s: (s == "Yes").mean()).reset_index(name="Churn Rate")
    fig = px.bar(dependents, x="Dependents", y="Churn Rate", text=dependents["Churn Rate"].map(lambda x: f"{x:.1%}"), title="Churn by Dependents")
    fig.update_yaxes(tickformat=".0%")
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Customer Data")
st.dataframe(filtered.drop(columns=["SeniorCitizenStatus", "Tenure Group"], errors="ignore"), use_container_width=True, hide_index=True)
st.caption("Rates show observed associations in this dataset; they do not prove causation.")
