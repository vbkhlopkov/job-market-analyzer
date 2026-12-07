import urllib.request
from pathlib import Path

import pandas as pd

CSV_PATH = Path("data/job_postings.csv")
CSV_URL = "https://huggingface.co/datasets/xanderios/linkedin-job-postings/resolve/main/job_postings.csv"

# LinkedIn bookkeeping fields: they differ between reposts of the same job,
# so they are ignored when looking for duplicates.
IGNORED_FOR_DEDUP = [
    "job_id", "applies", "original_listed_time", "views", "job_posting_url",
    "application_url", "expiry", "closed_time", "listed_time", "sponsored", "scraped",
]

if not CSV_PATH.exists():
    print(f"Downloading {CSV_URL} (~135 MB)...")
    CSV_PATH.parent.mkdir(exist_ok=True)
    urllib.request.urlretrieve(CSV_URL, CSV_PATH)

ds = pd.read_csv(CSV_PATH)
ds = ds.dropna(subset=["title", "description"])
dedup_columns = [c for c in ds.columns if c not in IGNORED_FOR_DEDUP]
ds = ds.drop_duplicates(subset=dedup_columns).reset_index(drop=True)

documents = (ds["title"] + ". " + ds["description"]).tolist()
print(f"Loaded {len(documents)} documents")

n_tokens = sum(len(doc.split()) for doc in documents)
print(f"{len(documents)} documents, {n_tokens} tokens, "
      f"{n_tokens // len(documents)} tokens/doc on average")
