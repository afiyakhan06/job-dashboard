import pandas as pd
import plotly.express as px
import streamlit as st

df = pd.read_csv("jobs_small.csv.gz").drop_duplicates()

loc = df["location"].dropna().str.replace(r"\(.*?\)", "", regex=True)
loc = loc.str.replace("Bangalore/Bengaluru", "Bengaluru")
loc = loc.str.replace("Hybrid - ", "")
loc = loc.str.split(",").explode().str.strip()
loc = loc.replace({"Bangalore": "Bengaluru", "Gurgaon": "Gurugram"})

st.title("India Job Market Dashboard")
st.caption("Source: Naukri job postings, March 2023 (Kaggle)")
city = st.selectbox("City", ["All"] + loc.value_counts().head(10).index.tolist())
city = st.selectbox("City", ["All"] + loc.value_counts().head(10).index.tolist())
if city != "All":
    df = df.loc[loc[loc == city].index.unique()]

skills = df[[f"skill_{i}" for i in range(1, 9)]].stack().str.lower().str.strip()
st.metric("Jobs", len(df))
st.plotly_chart(px.bar(skills.value_counts().head(15), title="Top skills"))