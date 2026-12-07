import sys

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from load_corpus import documents, ds

TOP_K = 5

query = " ".join(sys.argv[1:])
if not query:
    sys.exit('Usage: python baseline_search.py "your query"')

vectorizer = TfidfVectorizer(stop_words="english")
doc_matrix = vectorizer.fit_transform(documents)
query_vec = vectorizer.transform([query])

scores = cosine_similarity(query_vec, doc_matrix).ravel()
top = scores.argsort()[::-1][:TOP_K]

print(f'\nQuery: "{query}"')
for rank, idx in enumerate(top, 1):
    row = ds.loc[idx]
    snippet = " ".join(row["description"].split())[:150]
    print(f"{rank}. (score {scores[idx]:.3f}) {row['title']} ({row['location']}) - {snippet}...")
