from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased")

sentences = [
    "We are seeking a talented and experienced Machine Learning Engineer with expertise in GCP, Vertex AI, AWS, AI, and ML Operations.",
    "Common conditions treated by Home Hospital include heart failure, COPD, pneumonia and cellulitis.",
    "Henderson Harbor Group is a premier executive search and consulting firm.",
]

for text in sentences:
    tokens = tokenizer.tokenize(text)
    ids = tokenizer(text)["input_ids"]
    print(repr(text))
    print(f"{len(text.split())} words -> {len(tokens)} tokens: {tokens}")
    print(f"ids: {ids}\n")

print(f"Vocabulary size: {tokenizer.vocab_size}")
