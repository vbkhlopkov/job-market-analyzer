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

**Question:** In the LinkedIn job posting 'Administrative Coordinator, Evenings - MGH Home
Hospital Team', what is the work schedule, what education is required, and which medical
conditions does the Home Hospital treat?

**Answer:**

> 1. **Work Schedule**: The job is available for the evenings, which implies that the work will
>    be performed during the evening hours.
> 2. **Education**: There is no specific educational requirement mentioned in the job posting.
> 3. **Medical Conditions Treated**: The hospital, MGH, specifically treats "adult acute and
>    chronic illnesses." This suggests that the home hospital team is dedicated to providing
>    care for individuals with various medical conditions, including acute illnesses that
>    require immediate attention and chronic conditions that require ongoing management. This
>    could include conditions such as diabetes, heart disease, or other serious health issues
>    that require regular medical supervision and treatment.

**Verdict:** the model has not seen the posting and answers from the job title alone.
- Schedule: vague but not wrong. "Evenings" is just repeated from the title; the actual hours
  (12:00pm–8:30pm, Mon–Fri, weekend rotation) are missing.
- Education: wrong. It claims there is no requirement; the posting requires a high school
  diploma and prefers a bachelor's degree.
- Conditions: hallucinated. The quote "adult acute and chronic illnesses" is invented, and the
  guesses (diabetes, heart disease) mostly miss the real list; only heart disease loosely
  matches heart failure.

**What the posting actually says (ground truth for Week 5):**
- Schedule: full-time, 40 hours, Monday–Friday 12:00pm–8:30pm, with a rotation for weekend
  and holiday shifts.
- Education: high school diploma required, bachelor's degree preferred; hospital
  administrative experience preferred.
- Conditions: heart failure, COPD, pneumonia, skin infections such as cellulitis, urinary
  tract infections.
