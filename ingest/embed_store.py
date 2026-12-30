
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient, models
from ingest.parser import extract_all_pdfs
from ingest.chunker import fixed_size_chunk, heading_based_chunk

COLLECTION = "manual_chunks"

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
client = QdrantClient(path="./qdrant_data")


def prepare_chunks():
    pages = extract_all_pdfs()

    strategy_a = fixed_size_chunk(pages)
    strategy_b = heading_based_chunk(pages)

    all_chunks = []

    for chunk in strategy_a:
        chunk["metadata"]["strategy"] = "fixed"
        all_chunks.append(chunk)

    for chunk in strategy_b:
        chunk["metadata"]["strategy"] = "heading"
        all_chunks.append(chunk)

    return all_chunks


def store_chunks(chunks):
    if client.collection_exists(COLLECTION):
        client.delete_collection(COLLECTION)

    client.create_collection(
        collection_name=COLLECTION,
        vectors_config=models.VectorParams(
            size=384,
            distance=models.Distance.COSINE
        )
    )

    texts = [chunk["text"] for chunk in chunks]
    embeddings = model.encode(
        texts,
        normalize_embeddings=True
    )

    points = []

    for index, chunk in enumerate(chunks):
        points.append(
            models.PointStruct(
                id=index,
                vector=embeddings[index].tolist(),
                payload={
                    "text": chunk["text"],
                    **chunk["metadata"]
                }
            )
        )

    client.upsert(
        collection_name=COLLECTION,
        points=points
    )

    print("Stored chunks:", len(points))


def search_chunks(question, strategy=None, limit=3):
    query_vector = model.encode(
        question,
        normalize_embeddings=True
    ).tolist()

    query_filter = None

    if strategy:
        query_filter = models.Filter(
            must=[
                models.FieldCondition(
                    key="strategy",
                    match=models.MatchValue(value=strategy)
                )
            ]
        )

    results = client.query_points(
        collection_name=COLLECTION,
        query=query_vector,
        query_filter=query_filter,
        limit=limit
    ).points

    return results


if __name__ == "__main__":
    chunks = prepare_chunks()
    print("Total chunks prepared:", len(chunks))

    store_chunks(chunks)

    print("\nTesting search:")
    results = search_chunks(
    "ஊழியர்கள் விடுப்பு எப்படிக் கோரலாம்?",
    strategy="heading"
)

    for result in results:
        print("\nScore:", round(result.score, 4))
        print("Source:", result.payload["source"])
        print("Page:", result.payload["page"])
        print("Text:", result.payload["text"][:250])
