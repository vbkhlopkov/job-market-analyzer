# Week 1 Notes

## TF-IDF baseline: test queries

### Good query

**Query:** `data scientist python machine learning`

Results are relevant: all top 5 are Machine Learning Engineer / Data Scientist postings
(top score 0.523). The query words appear literally in titles and descriptions, which is
exactly what TF-IDF is good at.

Side issue: before deduplication, results 3–5 were the same posting repeated three times.
`load_corpus.py` now drops rows with identical title + description: 33,245 → 30,587 documents
(2,658 duplicates removed).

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

### For comparison

- `nurse` vs `RN`: both work, because postings usually write "Registered Nurse (RN)", so the
  abbreviation and the full form co-occur in the text.
- `lawyer` vs `attorney`: `attorney` scores much higher (0.637 vs 0.259), since US postings
  mostly say *attorney*. `lawyer` still finds attorney jobs only because some descriptions
  contain both words.

## Time capsule (LLM without RAG)

**Model:** qwen2.5:1.5b

**Question:** TODO

**Answer:** TODO
