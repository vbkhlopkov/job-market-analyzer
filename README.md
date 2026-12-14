# Job Market Analyzer

## Project

Job Market Analyzer: an app that extracts required skills from job postings, classifies them by sector or seniority, and matches a pasted CV or profile text to the most relevant postings using embeddings.

## Corpus

- **Name:** LinkedIn Job Postings
- **Source:** https://huggingface.co/datasets/xanderios/linkedin-job-postings
- **Size:** 32,871 job postings after cleaning (33,245 with a title and description, minus 374 duplicates); ~517 tokens per posting on average. Each posting has a title and description, plus salary, location, experience level and work type.
- **Licence:** MIT

The CSV (~135 MB) is not stored in this repository: `load_corpus.py` downloads it from Hugging Face into `data/` on the first run.

Dataset card: [DATASET_CARD.md](DATASET_CARD.md).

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
python llm_check.py capsule
python tokenizer_check.py
python pipeline_check.py
python enrich_corpus.py
```

## Week 1 Progress

I set up the repository with a virtual environment, a `.gitignore` and a `requirements.txt`, and wrote `load_corpus.py` and a TF-IDF search baseline (`baseline_search.py`). I chose the LinkedIn Job Postings dataset (~33,000 postings, MIT licence) because job descriptions are long, varied English texts with useful metadata (salary, location, experience level) for a job market search project. The first test query, "data scientist python machine learning", returned relevant results, but positions 3–5 were the exact same posting repeated three times. The dataset contains reposts of the same job that differ only in LinkedIn fields (ID, URLs, views, applies, timestamps, sponsored flag), so I added a deduplication step to `load_corpus.py` that compares all other fields; the same posting in different cities is kept, and 374 reposts were removed (33,245 → 32,871). I also installed Ollama and call qwen2.5:1.5b from Python in `llm_check.py`; its answer to a corpus-specific question is saved as a time capsule in `notes/week_1.md`.

## Week 2 Progress

I classified a sample of 40 job postings by sector with the zero-shot model `valhalla/distilbart-mnli-12-1` and saved the result in `results/sector_sample.csv`. The model is right and confident when the title states the sector: "Mainframe Cobol Developer" scores 0.82 for information technology. It is also confidently wrong: "Fleet Maintenance Manager" is labeled legal with a score of 0.38. Renaming the label "information technology" to "software and IT jobs" changed the top sector for 3 of the 40 postings, including a .NET developer that became "legal".
