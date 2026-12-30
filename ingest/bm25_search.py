
import re
from rank_bm25 import BM25Okapi
from ingest.embed_store import prepare_chunks


def tokenize(text):
    return re.findall(r"\w+", text.lower(), flags=re.UNICODE)


class BM25Search:

    def __init__(self, chunks):
        self.chunks = chunks

        self.tokenized_chunks = [
            tokenize(chunk["text"])
            for chunk in chunks
        ]

        self.bm25 = BM25Okapi(self.tokenized_chunks)

    def search(self, question, strategy=None, limit=3):

        query_tokens = tokenize(question)
        scores = self.bm25.get_scores(query_tokens)

        results = []

        for index, score in enumerate(scores):
            chunk = self.chunks[index]

            if strategy and chunk["metadata"]["strategy"] != strategy:
                continue

            results.append({
                "score": float(score),
                "payload": {
                    "text": chunk["text"],
                    **chunk["metadata"]
                }
            })

        results.sort(
            key=lambda result: result["score"],
            reverse=True
        )

        return results[:limit]


if __name__ == "__main__":

    print("Preparing chunks...")

    chunks = prepare_chunks()
    bm25 = BM25Search(chunks)

    print("Total chunks:", len(chunks))

    question = "How do employees request planned leave?"

    print("\nBM25 Search Results:")

    results = bm25.search(
        question,
        strategy="heading",
        limit=3
    )

    for result in results:
        print("\nScore:", round(result["score"], 4))
        print("Source:", result["payload"]["source"])
        print("Page:", result["payload"]["page"])
        print("Text:", result["payload"]["text"][:250])
