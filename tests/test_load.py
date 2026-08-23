from utils.data_loader import load_jobs

df = load_jobs("data/job_board_data.json")

print("Shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst Job:")
print(df.iloc[0])