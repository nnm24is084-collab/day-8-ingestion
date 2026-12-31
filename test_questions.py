from ingest.embed_store import search_chunks, prepare_chunks

questions = [
    ("How do employees request planned leave?",
     "employee_hr_policy_manual.pdf", "employee portal"),

    ("When should unexpected absence be reported?",
     "employee_hr_policy_manual.pdf", "before start time"),

    ("What is the standard office schedule?",
     "employee_hr_policy_manual.pdf", "9:00"),

    ("What approval is needed for remote work?",
     "employee_hr_policy_manual.pdf", "manager"),

    ("How should employees protect passwords?",
     "it_security_policy_manual.pdf", "passphrase"),

    ("How should staff report phishing emails?",
     "it_security_policy_manual.pdf", "phishing"),

    ("How should confidential information be shared?",
     "it_security_policy_manual.pdf", "authorized"),

    ("What should happen if a device is lost?",
     "it_security_policy_manual.pdf", "lost"),

    ("What details should a support ticket contain?",
     "customer_support_operations_manual.pdf", "issue"),

    ("How are support tickets prioritized?",
     "customer_support_operations_manual.pdf", "priority"),
]


chunks = prepare_chunks()

for strategy in ["fixed", "heading"]:
    hits = 0

    print("\n==========", strategy.upper(), "==========")

    for question, expected_source, keyword in questions:
        results = search_chunks(question, strategy=strategy, limit=3)

        found = any(
            result.payload["source"] == expected_source
            and keyword.lower() in result.payload["text"].lower()
            for result in results
        )

        if found:
            hits += 1

        print(
            "HIT" if found else "MISS",
            "-",
            question
        )

    average_size = sum(
        len(chunk["text"])
        for chunk in chunks
        if chunk["metadata"]["strategy"] == strategy
    ) / sum(
        1 for chunk in chunks
        if chunk["metadata"]["strategy"] == strategy
    )

    print("\nHit rate:", hits, "/ 10")
    print("Average chunk size:", round(average_size, 2), "characters")