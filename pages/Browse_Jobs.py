import streamlit as st
import pandas as pd
from utils.sidebar import show_sidebar
from utils.data_loader import load_jobs

st.set_page_config(
    page_title="Browse Jobs",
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



df = load_jobs()

st.title("🔍 Browse Jobs")


# Sidebar Filters
st.sidebar.header("Filters")

# Search Job Title
search_term = st.sidebar.text_input(
    "Search Job Title"
)


# Source
source = st.sidebar.selectbox(
    "Source",
    ["All"] + sorted(df["source"].dropna().unique())
)

# Domain
domain = st.sidebar.selectbox(
    "Domain",
    ["All"] + sorted(df["domain"].dropna().unique())
)

# Location
location = st.sidebar.selectbox(
    "Location",
    ["All"] + sorted(df["location"].dropna().unique())
)

skill_options = ["All"]

all_tags = []

for tags in df["job_tags"].dropna():
    all_tags.extend(
        [tag.strip() for tag in str(tags).split(",")]
    )

skill_options.extend(
    sorted(list(set(all_tags)))
)

selected_skill = st.sidebar.selectbox(
    "Skill",
    skill_options
)

experience = st.sidebar.slider(
    "Minimum Experience",
    0,
    15,
    0
)

# Apply Filters
filtered_df = df.copy()

if source != "All":
    filtered_df = filtered_df[
        filtered_df["source"] == source
    ]

if domain != "All":
    filtered_df = filtered_df[
        filtered_df["domain"] == domain
    ]

if location != "All":
    filtered_df = filtered_df[
        filtered_df["location"] == location
    ]

if selected_skill != "All":

    filtered_df = filtered_df[
        filtered_df["job_tags"]
        .astype(str)
        .str.contains(
            selected_skill,
            case=False,
            na=False
        )
    ]

if search_term:

    filtered_df = filtered_df[
        filtered_df["title"]
        .str.contains(
            search_term,
            case=False,
            na=False
        )
    ]

filtered_df = filtered_df[
    pd.to_numeric(
        filtered_df["minExperienceRequired"],
        errors="coerce"
    ).fillna(0)
    >= experience
]

st.write(
    f"### Jobs Found: {len(filtered_df)}"
)

# Job Cards
for _, row in filtered_df.head(50).iterrows():

    with st.expander(
        f"{row['title']} | {row['company_name']}"
    ):

        st.write(
            f"📍 Location: {row['location']}"
        )

        st.write(
            f"🏢 Company: {row['company_name']}"
        )

        st.write(
            f"💼 Domain: {row['domain']}"
        )

        st.write(
            f"🔗 Source: {row['source']}"
        )

        st.write(
            f"🧠 Skills: {row['skills']}"
        )

        st.write(
            f"📌 Skills & Tags: {row['job_tags']}"
        )

        st.write(
            f"📄 Description:"
        )

        st.write(
            str(row["description"])[:1000]
        )