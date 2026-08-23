from utils.data_loader import load_jobs
from utils.preprocessing import *

print("Loading dataset...")

df = load_jobs("data/job_board_data.json")

print("Original Shape:", df.shape)

df = clean_jobs(df)

df = remove_duplicates(df)

df["source"] = df["via"].apply(clean_source)
df["job_tags"] = df.apply(
    lambda row: generate_tags(
        row["skills"],
        row["minExperienceRequired"]
    ),
    axis=1
)

print("After Deduplication:", df.shape)

df.to_csv(
    "data/processed_jobs.csv",
    index=False
)

print("CSV saved successfully!")