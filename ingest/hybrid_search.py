
from ingest.bm25_search import BM25Search
from ingest.embed_store import prepare_chunks, search_chunks


def reciprocal_rank_fusion(
    bm25_results,
    dense_results,
    k=60,
    limit=5
):
    scores = {}
    documents = {}

    # Process BM25 rankings
    for rank, result in enumerate(bm25_results, start=1):
        payload = result["payload"]
        key = (payload["source"], payload["page"],
               payload["text"])

        scores[key] = scores.get(key, 0) + 1 / (k + rank)
        documents[key] = payload

    # Process dense rankings
    for rank, result in enumerate(dense_results, start=1):
        payload = result.payload
        key = (payload["source"], payload["page"],
               payload["text"])

        scores[key] = scores.get(key, 0) + 1 / (k + rank)
        documents[key] = payload

    ranked = sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return [
        {
            "score": score,
            "payload": documents[key]
        }
        for key, score in ranked[:limit]
    ]


def hybrid_search(question, bm25, strategy=None, limit=5):

    bm25_results = bm25.search(
        question,
        strategy=strategy,
        limit=20
    )

    dense_results = search_chunks(
        question,
        strategy=strategy,
        limit=20
    )

    return reciprocal_rank_fusion(
        bm25_results,
        dense_results,
        limit=limit
    )


if __name__ == "__main__":

    print("Preparing chunks...")

    chunks = prepare_chunks()
    bm25 = BM25Search(chunks)

    question = "How do employees request planned leave?"

    results = hybrid_search(
        question,
        bm25,
        strategy="heading",
        limit=5
    )

    print("\nHYBRID SEARCH RESULTS")

    for result in results:
        print("\nRRF Score:", round(result["score"], 5))
        print("Source:", result["payload"]["source"])
        print("Page:", result["payload"]["page"])
        print("Text:", result["payload"]["text"][:250])
