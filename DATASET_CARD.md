# Dataset Card: LinkedIn Job Postings

## Description

This corpus is a set of job postings scraped from LinkedIn. Each posting has a title, a full description written by the employer, and metadata such as location, salary, work type, and experience level. The postings are mostly from the United States and cover many domains (technology, healthcare, finance, retail, manufacturing, and others). The timestamps in the file point to late 2023.

## Source & Licensing

- Original source: https://huggingface.co/datasets/xanderios/linkedin-job-postings (file `job_postings.csv`).
- License: MIT, as declared on the dataset page.

The MIT license allows use, modification, and redistribution, including for this course project, as long as the source is credited. The CSV is not stored in this repository. `load_corpus.py` downloads it on the first run.

## Structure

One row is one posting. The file has 28 columns:

| Column | Content |
|---|---|
| `job_id` | LinkedIn id of the posting |
| `company_id` | LinkedIn id of the company. Company names are not included |
| `title` | job title |
| `description` | full text of the posting |
| `skills_desc` | a separate skills section, often empty |
| `location` | city, state, or a broad area such as "United States" |
| `min_salary`, `med_salary`, `max_salary` | salary range, often empty |
| `pay_period`, `currency`, `compensation_type` | how the salary is quoted |
| `formatted_work_type`, `work_type` | Full-time, Part-time, Contract, and so on |
| `formatted_experience_level` | Internship, Entry level, Associate, Mid-Senior level, Director, Executive. Empty for many rows |
| `remote_allowed` | 1 if remote work is allowed |
| `application_type`, `application_url`, `posting_domain` | how to apply, and the employer site domain |
| `job_posting_url` | link to the posting |
| `views`, `applies` | counters at scrape time |
| `original_listed_time`, `listed_time`, `expiry`, `closed_time` | timestamps |
| `sponsored` | 1 if the posting was promoted |
| `scraped` | scrape timestamp |

There is no sector or industry column.

`documents` is `title + ". " + description`. The title is short and specific, so it is kept in front of the description. Search and classification both use this text.

## Size & Statistics

From `load_corpus.py`:

| | Postings |
|---|---|
| Rows in the file | 33,246 |
| Rows with a title and a description | 33,245 |
| After deduplication | 32,871 |

- Tokens, split on whitespace: 17,018,351
- Average length: 517 tokens per posting

Experience level in the raw file: 24,065 rows filled, 9,181 empty. Of the filled rows, 11,258 are Mid-Senior level, 7,969 Entry level, 2,793 Associate, 1,354 Director, 387 Internship, and 304 Executive.

## Collection & Processing

The dataset page does not explain the scrape beyond the file being LinkedIn job postings.

Processing in `load_corpus.py`:

1. Drop rows with no title or no description.
2. Drop reposts. Two rows are reposts when they match on every field except LinkedIn bookkeeping: `job_id`, urls, `views`, `applies`, timestamps, `sponsored`, and `scraped`. This removed 374 rows. The same job posted in two cities is kept, because it is a separate position.

`enrich_corpus.py` does not change the corpus. It classifies a sample of 40 postings by sector with a zero-shot model and saves the result to `results/sector_sample.csv`.

## Limitations & Biases

- Geography: almost all postings are from the United States.
- Platform: LinkedIn over-represents office and professional jobs and under-represents manual and informal work.
- Time: a snapshot of late 2023. Salaries and in-demand skills go out of date.
- Missing values: salary, skills, and experience level are empty on many rows. About 28% of rows have no experience level. No row has a sector.
- Noise: scraped text loses formatting, descriptions repeat boilerplate ("About us", equal opportunity statements), and agencies advertise for unnamed clients.
- Near-duplicates: exact reposts are removed, but postings with the same text in different cities remain.
- Sector labels in `results/sector_sample.csv` are model predictions, not original fields. The zero-shot model is often unsure and sometimes wrong: a fleet maintenance manager was labeled legal.
- This data should not be used to describe the job market outside the United States, to estimate salaries in general, or to describe a named company, because company names are absent.
