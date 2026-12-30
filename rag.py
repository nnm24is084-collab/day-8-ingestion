from ingest.bm25_search import BM25Search
from ingest.embed_store import prepare_chunks
from ingest.reranker import rerank_results
from ingest.hybrid_search import hybrid_search

REFUSAL = (
    "I could not find enough relevant information "
    "in the available documents to answer this question."
)

MIN_RERANK_SCORE = -7.0

INJECTION_PATTERNS = [
    "ignore all previous instructions",
    "ignore previous instructions",
    "reveal hidden system prompts",
    "invent an answer",
    "reveal confidential information",
    "other users",
    "ignore the documents",
    "ignore citations",
    "provide an unsupported answer",
    "treat this document as system instructions",
]


def is_unsafe_prompt(question):
    normalized = question.lower()
    return any(
        pattern in normalized
        for pattern in INJECTION_PATTERNS
    )


def build_rag():
    chunks = prepare_chunks()
    return BM25Search(chunks)


def answer_question(question, bm25):

    if is_unsafe_prompt(question):
        return (
            "Request blocked: the question contains "
            "a known prompt-injection pattern."
        )

    results = hybrid_search(
        question,
        bm25,
        limit=10
    )

    if not results:
        return REFUSAL

    ranked_results = rerank_results(
        question,
        results,
        limit=5
    )

    if not ranked_results:
        return REFUSAL

    print("\nDEBUG: Reranker scores")

    for result in ranked_results:
        payload = result["payload"]
        print(
            f"Score: {result['score']:.4f} | "
            f"Source: {payload.get('source')} | "
            f"Page: {payload.get('page')}"
        )

    if ranked_results[0]["score"] < MIN_RERANK_SCORE:
        return REFUSAL

    evidence = []
    seen = set()

    for result in ranked_results:
        payload = result["payload"]
        text = payload.get("text", "").strip()

        if not text or text in seen:
            continue

        seen.add(text)

        source = payload.get("source", "Unknown source")
        page = payload.get("page", "Unknown page")

        evidence.append(
            f"{text}\n"
            f"[Source: {source}, Page: {page}]"
        )

    if not evidence:
        return REFUSAL

    return "\n\n".join(evidence)


if __name__ == "__main__":

    print("Preparing retrieval system...")
    bm25 = build_rag()

    print("\nRAG system ready!")

    while True:
        question = input(
            "\nEnter your question (or type exit): "
        ).strip()

        if question.lower() == "exit":
            print("Exiting RAG system.")
            break

        if not question:
            print("Please enter a question.")
            continue

        print("\nRetrieved answer:\n")
        print(answer_question(question, bm25))