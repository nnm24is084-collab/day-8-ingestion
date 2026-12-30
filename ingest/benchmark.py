
from ingest.embed_store import prepare_chunks, search_chunks
from ingest.bm25_search import BM25Search
from ingest.hybrid_search import hybrid_search
from ingest.reranker import rerank_results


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


print("Preparing chunks...")
chunks = prepare_chunks()

print("Preparing BM25 index...")
bm25 = BM25Search(chunks)


def evaluate(results, expected_source, keyword):
    return any(
        result["payload"]["source"] == expected_source
        and keyword.lower() in result["payload"]["text"].lower()
        for result in results
    )


methods = {
    "Dense Search": [],
    "Hybrid Search": [],
    "Hybrid + Reranking": []
}


for question, expected_source, keyword in questions:

    # 1. Dense vector search
    dense_results = search_chunks(
        question,
        limit=20
    )

    dense_results = [
        {
            "score": result.score,
            "payload": result.payload
        }
        for result in dense_results
    ]

    # 2. Hybrid search
    hybrid_results = hybrid_search(
        question,
        bm25,
        limit=20
    )

    # 3. Hybrid + reranking
    reranked_results = rerank_results(
        question,
        hybrid_results,
        limit=5
    )

    methods["Dense Search"].append(
        evaluate(dense_results[:5], expected_source, keyword)
    )

    methods["Hybrid Search"].append(
        evaluate(hybrid_results[:5], expected_source, keyword)
    )

    methods["Hybrid + Reranking"].append(
        evaluate(reranked_results, expected_source, keyword)
    )


print("\n========== DAY 9 BENCHMARK ==========")

for method, results in methods.items():

    hits = sum(results)
    total = len(questions)
    accuracy = (hits / total) * 100

    print(f"\n{method}")
    print(f"Hits: {hits}/{total}")
    print(f"Hit Rate: {accuracy:.2f}%")


print("\n========== QUESTION-WISE RESULTS ==========")

for index, (question, _, _) in enumerate(questions):

    print(f"\n{index + 1}. {question}")

    for method, results in methods.items():
        print(
            f"  {method}:",
            "HIT" if results[index] else "MISS"
        )
