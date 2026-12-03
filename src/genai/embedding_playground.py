from src.genai.embeddings import embed_texts

# Pairs of sentences. How similar in meaning do you think each pair is?
PAIRS = [
    ("How do I get a refund?", "I want my money back."),
    ("My parcel arrived damaged.", "The package was broken when it came."),
    ("How much does express delivery cost?", "What is the charge for next-day shipping?"),
    ("How do I reset my password?", "Can I pay with UPI?"),
    ("I love watching cricket.", "What is your return policy?"),
    ("You can return opened shampoo.", "You cannot return opened shampoo."),
]

first_sentences = embed_texts([a for a, b in PAIRS])
second_sentences = embed_texts([b for a, b in PAIRS])

# For normalised embeddings, the dot product is the cosine similarity
scored = [
    (float(vec_a @ vec_b), a, b)
    for (a, b), vec_a, vec_b in zip(PAIRS, first_sentences, second_sentences)
]

print("similarity | sentence A  /  sentence B")
print("-----------|----------------------------")
for similarity, a, b in sorted(scored, reverse=True):
    print(f"{similarity:>10.2f} | {a}  /  {b}")
