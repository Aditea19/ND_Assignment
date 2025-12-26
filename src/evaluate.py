from rag import ask

TESTS = [
    ("Can I cancel my order after shipping?", "Orders cannot be cancelled once they have been shipped."),
    ("How long does express shipping take?", "Express shipping takes 2–3 business days."),
    ("Are digital products refundable?", "Digital products are non-refundable."),
    ("Do you ship outside India?", "We currently ship only within India."),
    ("Can I get a refund after 30 days?", "The provided documents do not contain this information."),
    ("Who is the CEO of this company?", "The provided documents do not contain this information."),
]

def evaluate():
    print("\nEvaluation Results\n" + "-"*40)
    for q, expected in TESTS:
        ans = ask(q)
        print(f"\nQ: {q}")
        print(f"Expected: {expected}")
        print(f"Model: {ans}")

        if expected.lower() in ans.lower():
            print("Score: ✅")
        elif "not contain" in ans.lower():
            print("Score: ⚠️")
        else:
            print("Score: ❌")

if __name__ == "__main__":
    evaluate()
