import sys

from src.genai.knowledge import load_chunks
from src.genai.rag import MAX_DISTANCE, retrieve
from src.genai.rag_chat import build_context

# Use the question typed after the command, or a default one
question = " ".join(sys.argv[1:]) or "How do I get my money back for something I bought?"

# Rank EVERY section in the help centre, closest first
ranking = retrieve(question, k=len(load_chunks()))

print(f"QUESTION: {question}")
print(f"Cutoff (MAX_DISTANCE): {MAX_DISTANCE}")
print()
print("RANKING OF EVERY SECTION (smaller distance = closer in meaning)")
for rank, result in enumerate(ranking, start=1):
    if result["distance"] > MAX_DISTANCE:
        decision = "too far     "
    elif rank > 3:
        decision = "not top 3   "
    else:
        decision = "SENT        "
    print(f"  {decision} {result['distance']:.3f}  {result['title']}")

# Build exactly the message that rag_chat.py would send to the model
kept = [result for result in ranking[:3] if result["distance"] <= MAX_DISTANCE]
context = build_context(kept) if kept else "(nothing relevant was found in the help centre)"

print()
print("THE MESSAGE THE MODEL WILL RECEIVE")
print("----------------------------------")
print(f"Context from the ShopSmart help centre:\n{context}\n\nCustomer question: {question}")
