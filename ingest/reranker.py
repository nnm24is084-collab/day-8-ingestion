
from sentence_transformers import CrossEncoder
from ingest.hybrid_search import hybrid_search
from ingest.bm25_search import BM25Search
from ingest.embed_store import prepare_chunks


MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"

print("Loading reranker model...")

reranker = CrossEncoder(MODEL_NAME)


def rerank_results(question, results, limit=5):

    if not results:
        return []

    pairs = [
        (question, result["payload"]["text"])
        for result in results
    ]

    scores = reranker.predict(pairs)

    reranked = []

    for result, score in zip(results, scores):
        reranked.append({
            "score": float(score),
            "payload": result["payload"]
        })

    reranked.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return reranked[:limit]


if __name__ == "__main__":

    print("\nPreparing chunks...")

    chunks = prepare_chunks()
    bm25 = BM25Search(chunks)

    question = "How do employees request planned leave?"

    print("\nRunning hybrid search...")

    results = hybrid_search(
        question,
        bm25,
        strategy="heading",
        limit=20
    )

    print("\nRunning reranker...")

    final_results = rerank_results(
        question,
        results,
        limit=5
    )

    print("\nFINAL RERANKED RESULTS")

    for result in final_results:
        print("\nReranker Score:", round(result["score"], 4))
        print("Source:", result["payload"]["source"])
        print("Page:", result["payload"]["page"])
        print("Text:", result["payload"]["text"][:250])
