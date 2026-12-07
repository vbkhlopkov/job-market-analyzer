# Week 1 Notes

## TF-IDF baseline: test queries

### Good query

**Query:** `data scientist python machine learning`

Results are relevant: all top 5 are Machine Learning Engineer / Data Scientist postings
(top score 0.523). The query words appear literally in titles and descriptions, which is
exactly what TF-IDF is good at.

Side issue: before deduplication, results 3–5 were the same posting repeated three times.
`load_corpus.py` now drops rows with identical title + description.

### Bad query

**Query:** TODO

TODO: what went wrong (e.g. a synonym or abbreviation the system misses).

## Time capsule (LLM without RAG)

**Model:** qwen2.5:1.5b

**Question:** TODO

**Answer:** TODO
