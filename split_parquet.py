import pandas as pd

print("Loading CSV...")

df = pd.read_csv(
    "data/processed_jobs.csv",
    low_memory=False
)

print("Splitting dataset...")

mid = len(df) // 2

part1 = df.iloc[:mid]
part2 = df.iloc[mid:]

print("Saving Parquet files...")

part1.to_parquet(
    "data/processed_jobs_part1.parquet",
    index=False
)

part2.to_parquet(
    "data/processed_jobs_part2.parquet",
    index=False
)

print("Done!")
print("Part 1 Shape:", part1.shape)
print("Part 2 Shape:", part2.shape)