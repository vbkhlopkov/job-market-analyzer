import sys

import ollama

MODEL = "qwen2.5:1.5b"

TIME_CAPSULE_QUESTION = (
    "In the LinkedIn job posting 'Administrative Coordinator, Evenings - MGH Home Hospital Team', "
    "what is the work schedule, what education is required, and which medical conditions "
    "does the Home Hospital treat?"
)

if sys.argv[1:] == ["capsule"]:
    question = TIME_CAPSULE_QUESTION
else:
    question = " ".join(sys.argv[1:]) or "Explain TF-IDF in two sentences."

response = ollama.chat(
    model=MODEL,
    messages=[{"role": "user", "content": question}],
)
print(f"Q: {question}\n")
print(response["message"]["content"])
