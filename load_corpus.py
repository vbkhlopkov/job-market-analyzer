import sys
from pathlib import Path

import pandas as pd

CSV_PATH = Path("data/job_postings.csv")
SOURCE_URL = "https://huggingface.co/datasets/xanderios/linkedin-job-postings"

if not CSV_PATH.exists():
    sys.exit(f"{CSV_PATH} not found. Download job_postings.csv from {SOURCE_URL} into data/.")

ds = pd.read_csv(CSV_PATH)
ds = ds.dropna(subset=["title", "description"])
ds = ds.drop_duplicates(subset=["title", "description"]).reset_index(drop=True)

documents = (ds["title"] + ". " + ds["description"]).tolist()
print(f"Loaded {len(documents)} documents")

n_tokens = sum(len(doc.split()) for doc in documents)
print(f"{len(documents)} documents, {n_tokens} tokens, "
      f"{n_tokens // len(documents)} tokens/doc on average")
