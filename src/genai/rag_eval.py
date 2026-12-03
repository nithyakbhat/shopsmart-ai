from src.genai.rag import retrieve

# Questions the help centre DOES answer, with the section that should come back
COVERED = [
    ("How do I get my money back for something I bought?", "Returns and refunds"),
    ("My parcel was crushed when it arrived. What now?", "Damaged or wrong items"),
    ("How much does next-day delivery cost?", "Delivery times and charges"),
    ("Can I pay when the order arrives?", "Payment options"),
    ("I changed my mind before it shipped.", "Cancelling an order"),
    ("I forgot my login.", "Account and password help"),
    ("How many points do I get for spending 1,000 rupees?", "ShopSmart Rewards"),
    ("What time can I reach a human?", "Customer support hours"),
    ("Is your shampoo free of sulphates?", "Shampoo 250 ml"),
    ("Can I use the lotion on a rash?", "Body lotion 400 ml"),
]

# Questions the help centre does NOT answer
NOT_COVERED = [
    "Do you sell sofas?",
    "Who won the cricket match yesterday?",
    "Can you deliver outside India?",
    "Do you have a shop I can visit?",
]

print("=== QUESTIONS THE HELP CENTRE SHOULD ANSWER ===")
hits_in_top_3 = 0
covered_distances = []
for question, expected in COVERED:
    results = retrieve(question, k=3)
    titles = [result["title"] for result in results]
    covered_distances.append(results[0]["distance"])
    if expected in titles:
        hits_in_top_3 += 1
        rank = titles.index(expected) + 1
        outcome = f"found at rank {rank}"
    else:
        outcome = "MISSED"
    print(f"{question}")
    print(f"   expected: {expected} -> {outcome} | closest: {titles[0]} (distance {results[0]['distance']})")

print()
print(f"Right section in the top 3: {hits_in_top_3} of {len(COVERED)}")
print()

print("=== QUESTIONS THE HELP CENTRE CANNOT ANSWER ===")
uncovered_distances = []
for question in NOT_COVERED:
    top = retrieve(question, k=1)[0]
    uncovered_distances.append(top["distance"])
    print(f"{question}\n   closest: {top['title']} (distance {top['distance']})")

print()
print("=== CHOOSING A CUTOFF ===")
print(f"Covered questions:     closest distances run up to {max(covered_distances)}")
print(f"Not-covered questions: closest distances start at {min(uncovered_distances)}")
if max(covered_distances) < min(uncovered_distances):
    print("A cutoff between those two numbers separates the two groups cleanly.")
else:
    print("The two groups overlap, so no cutoff is perfect. Choose one by judgement.")
