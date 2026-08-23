from database.db import create_users_table

create_users_table()

import streamlit as st
from utils.sidebar import show_sidebar

# -----------------------------
# LOGIN CHECK
# -----------------------------

if not st.session_state.get(
    "logged_in",
    False
):
    st.switch_page(
        "pages/Authentication.py"
    )

import pandas as pd
import plotly.express as px
from utils.data_loader import load_jobs

st.set_page_config(
    page_title="AI Powered Job Board",
    layout="wide"
)

st.markdown("""
<style>
[data-testid="stSidebarNav"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)

show_sidebar()

# Load processed data


df = load_jobs()

st.title("🚀 AI Powered Job Board")

st.markdown("Browse and analyze jobs from multiple platforms")

# Metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Jobs", len(df))

col2.metric(
    "Companies",
    df["company_name"].nunique()
)

col3.metric(
    "Locations",
    df["location"].nunique()
)

col4.metric(
    "Domains",
    df["domain"].nunique()
)

st.divider()


# Top Domains Chart
st.subheader("Top Domains")


domain_counts = (
    df["domain"]
    .value_counts()
    .reset_index()
)

domain_counts.columns = ["Domain", "Count"]

fig = px.bar(
    domain_counts,
    x="Domain",
    y="Count"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Top Sources Chart
st.subheader("Top Sources")

source_counts = (
    df["source"]
    .value_counts()
    .reset_index()
)

source_counts.columns = ["Source", "Count"]

fig2 = px.bar(
    source_counts,
    x="Source",
    y="Count"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)