# Job Market Analyzer

## Project

TODO: one or two sentences describing the project.

## Corpus

- **Name:** LinkedIn Job Postings
- **Source:** https://huggingface.co/datasets/xanderios/linkedin-job-postings
- **Size:** 30,587 job postings after cleaning (33,245 with a title and description, minus 2,658 duplicates); ~511 tokens per posting on average. Each posting has a title and description, plus salary, location, experience level and work type.
- **Licence:** MIT

The CSV is not committed. Download `job_postings.csv` from the source page into `data/`.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
python load_corpus.py
python baseline_search.py "your query"
python llm_check.py
```

## Week 1 Progress

I set up the repository with a virtual environment, a `.gitignore` and a `requirements.txt`, and wrote `load_corpus.py` and a TF-IDF search baseline (`baseline_search.py`). I chose the LinkedIn Job Postings dataset (~33,000 postings, MIT licence) because job descriptions are long, varied English texts with useful metadata (salary, location, experience level) for a job market search project. The first test query, "data scientist python machine learning", returned relevant results, but positions 3–5 were the exact same posting repeated three times. The dataset contains duplicate postings (identical title and description), so I added a deduplication step to `load_corpus.py` with `drop_duplicates(subset=["title", "description"])`, which removed 2,658 postings (33,245 → 30,587).
