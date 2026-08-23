import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

import pandas as pd
from utils.data_loader import load_jobs

df = load_jobs()
print(df.columns.tolist())

print("\nFirst 10 rows:\n")

print(
    df[["title", "job_tags"]]
    .head(10)
)