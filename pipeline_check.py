from transformers import pipeline

clf = pipeline("sentiment-analysis",
               model="distilbert-base-uncased-finetuned-sst-2-english")

examples = [
    "This module is surprisingly useful.",
    "Are you ready to join our team and help us advance home health?",
    "This role may require local travel during times of staffing shortages or other extenuating circumstances.",
    "High school diploma required; bachelor's degree preferred.",
]

for text in examples:
    result = clf(text, truncation=True)
    print(f"{result[0]['label']:>8} ({result[0]['score']:.3f}) {text[:80]}")
