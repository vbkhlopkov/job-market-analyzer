from pathlib import Path

import pandas as pd
from transformers import pipeline

MODEL = "valhalla/distilbart-mnli-12-1"
HYPOTHESIS = "The sector of this job is {}."

# One label per posting. "other" catches postings that fit none of the rest.
SECTORS = [
    "information technology",
    "healthcare",
    "finance",
    "sales and marketing",
    "education",
    "manufacturing",
    "legal",
    "other",
]

# Same list, with one label renamed. The lab asks how the wording changes the results.
ALT_SECTORS = [
    "software and IT jobs" if label == "information technology" else label
    for label in SECTORS
]

SAMPLE_SIZE = 40
SEED = 42
OUT_PATH = Path("results/sector_sample.csv")

_classifier = None


def get_classifier():
    global _classifier
    if _classifier is None:
        _classifier = pipeline("zero-shot-classification", model=MODEL)
    return _classifier


def classify_sector(text, labels=None):
    """Classify one text into a sector. Used later by the web interface."""
    labels = list(labels or SECTORS)
    prediction = get_classifier()(
        text,
        candidate_labels=labels,
        hypothesis_template=HYPOTHESIS,
    )
    return {
        "label": prediction["labels"][0],
        "score": float(prediction["scores"][0]),
    }


def _same_sector(label, alt_label):
    renamed = {"information technology": "software and IT jobs"}
    return renamed.get(label, label) == alt_label or label == renamed.get(alt_label, alt_label)


def main():
    from load_corpus import ds

    sample = ds.sample(SAMPLE_SIZE, random_state=SEED)
    print(f"Classifying {SAMPLE_SIZE} postings, twice (one label is renamed the second time).")
    print("On CPU this can take 10-20 minutes. The first run also downloads the model.\n")

    rows = []
    for n, (_, row) in enumerate(sample.iterrows(), 1):
        text = f"{row['title']}. {row['description']}"
        pred = classify_sector(text, SECTORS)
        alt = classify_sector(text, ALT_SECTORS)
        print(f"{n}/{SAMPLE_SIZE}  {pred['score']:.2f}  {pred['label']}  |  {row['title'][:70]}")
        rows.append({
            "job_id": row["job_id"],
            "title": row["title"],
            "location": row["location"],
            "experience_level": row["formatted_experience_level"],
            "description": row["description"],
            "sector": pred["label"],
            "sector_score": round(pred["score"], 4),
            "sector_alt": alt["label"],
            "sector_alt_score": round(alt["score"], 4),
        })

    OUT_PATH.parent.mkdir(exist_ok=True)
    out = pd.DataFrame(rows)
    out.to_csv(OUT_PATH, index=False)

    changed = out[~out.apply(lambda r: _same_sector(r["sector"], r["sector_alt"]), axis=1)]
    print(f"\nSaved {len(out)} rows to {OUT_PATH}")
    print("\nSector counts:")
    print(out["sector"].value_counts().to_string())
    print(f"\nIT label chosen: {(out['sector'] == 'information technology').sum()} times")
    print(f"'software and IT jobs' chosen: {(out['sector_alt'] == 'software and IT jobs').sum()} times")
    print(f"Top sector changed to a different field: {len(changed)} of {len(out)}")
    if len(changed):
        print(changed[["title", "sector", "sector_alt"]].to_string(index=False))

    print("\nLowest confidence:")
    low = out.nsmallest(8, "sector_score")
    print(low[["title", "sector", "sector_score"]].to_string(index=False))


if __name__ == "__main__":
    main()
