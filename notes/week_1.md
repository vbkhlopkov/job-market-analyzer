# Week 1 Notes

## TF-IDF baseline: test queries

### Good query

**Query:** `data scientist python machine learning`

Results are relevant: all top 5 are Machine Learning Engineer / Data Scientist postings
(top score 0.523). The query words appear literally in titles and descriptions, which is
exactly what TF-IDF is good at.

### Bad query

**Query:** `work from home`

Results are wrong: the top 5 are "Administrative Coordinator, Evenings - MGH Home Hospital
Team" (×4 variants) and "Home Study Social Worker". TF-IDF matches the literal word *home*
("work" and "from" add little), so it returns hospital-at-home and home-visit jobs instead of
remote jobs. Postings that say *remote* or *telecommute* are missed because TF-IDF has no
notion of synonyms.

### Bad query 2

**Query:** `software engineer`

The top results are "Improvement Engineer", "Application Security Engineer" and "Process
Engineer". The query is matched as two independent words, so any posting that repeats
*engineer* a lot ranks high, even if it is not a software job. Only results 4–5 are real
software engineering roles.

## Time capsule (LLM without RAG)

**Model:** qwen2.5:1.5b

**Question:** TODO

**Answer:** TODO
