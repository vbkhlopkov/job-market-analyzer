# Week 2 Notes

## Step 1 - Subword tokenization

Model: `distilbert-base-uncased`. Vocabulary size: 30,522.

Sentences from the corpus:

- "We are seeking a talented and experienced Machine Learning Engineer with expertise in GCP, Vertex AI, AWS, AI, and ML Operations." 21 words, 28 tokens.
- "Common conditions treated by Home Hospital include heart failure, COPD, pneumonia and cellulitis." 13 words, 19 tokens.
- "Henderson Harbor Group is a premier executive search and consulting firm." 11 words, 12 tokens.

### A. Which words were split, and why?

`GCP` became `g` + `##cp`, `AWS` became `aw` + `##s`, `COPD` became `cop` + `##d`, and `cellulitis` became `cell` + `##uli` + `##tis`. These are rare abbreviations and a rare medical term, so they are not in the vocabulary as whole words. The tokenizer builds them from smaller pieces that are in the vocabulary. `##` means the piece continues the previous word. Common words stayed whole, including the surname `henderson`.

### B. Why are there more tokens than words?

Two reasons. Punctuation is a token of its own (commas and the final period), and rare words are split into several pieces. The third sentence has no rare words, so 11 words became 12 tokens: the only extra token is the period.

### C. Why are there more ids than tokens?

Every id list starts with 101 and ends with 102. 101 is `[CLS]`, a special token added at the start. 102 is `[SEP]`, a special token that marks the end. `tokenize()` does not show them, but the model receives them, so there are always two more ids than tokens.

## Step 2 - What `truncation` does

`truncation=True` cuts the input down to the maximum length the model accepts. For the sentiment model `distilbert-base-uncased-finetuned-sst-2-english` that length is 512 tokens. Without truncation, a longer text raises an error. Our postings average about 517 words, so many of them are over the limit, and the parameter has to be on for `enrich_corpus.py` and for any live user input. The cost is that the model only sees the beginning of a long posting. A sector or a requirement mentioned at the end is ignored. The four short sentences in `pipeline_check.py` are far below 512 tokens, so truncation does not change them.

The zero-shot pipeline truncates on its own (`only_first`): it cuts the posting and keeps the label hypothesis intact.

## Step 3 - Sector classification

Model: `valhalla/distilbart-mnli-12-1`, zero-shot, no training examples.

Labels: information technology, healthcare, finance, sales and marketing, education, manufacturing, legal, other.

Hypothesis: "The sector of this job is {}."

Sample: 40 postings drawn with `ds.sample(40, random_state=42)`, saved to `results/sector_sample.csv`. The corpus has no sector column, so this sample is the new field.

### What the model got right

It is confident when the job title says the sector outright. "Mainframe Cobol Developer" is information technology with score 0.82, and "Automation and IT gate technician" is information technology with score 0.93. Nurses and the veterinarian posting land on healthcare, "Process Engineer" lands on manufacturing, and "Bank Employee" lands on finance.

Most other scores are low, around 0.13 to 0.20. With eight labels the scores sum to 1, so a score near 0.13 means the model is barely choosing.

### Mistakes

"Fleet Maintenance Manager" (waste-hauling trucks) is labeled legal with score 0.38. That is one of the higher scores in the sample, and it is wrong: nothing in the title is legal work.

"Rendering Programmer Intern" is labeled healthcare (0.13). A graphics programmer is an IT role. "Instructional Designer" is labeled finance (0.13) instead of education, and "Turndown Attendant - Soho House Nashville" is labeled information technology (0.13). Legal is also overused: 8 of 40 postings, including an industrial engineer and an asphalt plant operator.

The sentiment check has the same kind of mismatch. The SST-2 model marks "Are you ready to join our team and help us advance home health?" as NEGATIVE (0.861). The sentence is a recruiting line, not a complaint. That model was trained on movie reviews, not job ads.

### Label wording

The label `information technology` was renamed to `software and IT jobs`, and the same 40 postings were classified again. The original name was chosen 7 times, the new name only 4 times. The top sector changed to a different field for 3 of 40 postings. "Turndown Attendant" moved from information technology to other, which is less wrong. "Programmer Analyst" moved from information technology to healthcare, and "Lead Developer (.Net & React)" moved from information technology to legal. Both of those are real IT jobs, so the new wording made them worse.

## Step 4 - Model card

Source: https://huggingface.co/valhalla/distilbart-mnli-12-1

1. It was uploaded by the Hugging Face user `valhalla`. It is a distilled version of `facebook/bart-large-mnli`: alternating layers are copied from that model (12 encoder layers and 1 decoder layer), then the student is fine-tuned again. The card points to Suraj Patil's distillbart-mnli repository for the training code.
2. It was fine-tuned on MNLI (Multi-Genre Natural Language Inference), the same data as `facebook/bart-large-mnli`. MNLI is sentence pairs from several genres (fiction, government, telephone, and others), where the task is to decide if one sentence follows from another. That is not similar to LinkedIn job postings. The model has to judge whether "The sector of this job is healthcare" follows from a job advert, which is a different kind of text, and that mismatch is a likely cause of the Step 3 mistakes.
3. The card does not document the license, so it does not say whether the model can be shipped in a commercial product.
4. The card reports a small accuracy drop against the teacher model: 87.08 matched accuracy, against 89.9 for `bart-large-mnli`. The card does not document biases, domain limits, or recommended use.
