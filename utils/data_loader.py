import pandas as pd
import streamlit as st


@st.cache_data
def load_jobs():

    df1 = pd.read_parquet(
        "data/processed_jobs_part1.parquet"
    )

    df2 = pd.read_parquet(
        "data/processed_jobs_part2.parquet"
    )

    df = pd.concat(
        [df1, df2],
        ignore_index=True
    )

    return df