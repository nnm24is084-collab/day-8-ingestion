
# Day 9 - Better Retrieval Benchmark

## 1. Objective

The objective of Day 9 is to improve document retrieval by combining
keyword-based BM25 search with dense vector search and cross-encoder
reranking.

## 2. Retrieval Methods

### Dense Search
Uses multilingual SentenceTransformer embeddings and Qdrant vector
similarity to retrieve relevant document chunks.

Embedding model: `paraphrase-multilingual-MiniLM-L12-v2`

### Hybrid Search
Combines BM25 keyword retrieval and dense vector retrieval using
Reciprocal Rank Fusion (RRF).

### Hybrid Search + Reranking
Retrieves candidates using hybrid search and reranks them using a
cross-encoder model.

Reranker: `cross-encoder/ms-marco-MiniLM-L-6-v2`

## 3. Benchmark Dataset

- Total questions: 10
- Source documents: 3 PDF manuals
- Evaluation metric: Top-5 hit rate
- Expected source and keyword were used to determine a hit.

## 4. Benchmark Results

| Retrieval Method | Hits | Hit Rate |
|---|---:|---:|
| Dense Search | 9/10 | 90% |
| Hybrid Search | 10/10 | 100% |
| Hybrid + Reranking | 10/10 | 100% |

## 5. Observations

1. Dense search achieved a 90% hit rate.
2. Hybrid search improved retrieval to 100%.
3. Hybrid search successfully retrieved the unexpected-absence
   policy question that dense search missed.
4. Cross-encoder reranking maintained the 100% hit rate.
5. Hybrid retrieval improved recall in this test set.

## 6. Conclusion

Combining BM25 keyword search with dense vector search improved
the retrieval hit rate from 90% to 100% on the 10-question
benchmark dataset.

Cross-encoder reranking maintained the same hit rate while
providing an additional relevance-ranking stage.

Further testing with larger datasets and Tamil queries is
recommended before making broader performance claims.

## 7. Limitations

- The benchmark contains only 10 questions.
- The source documents are English PDFs.
- The Tamil semantic search test was performed separately and
  was not included in the 10-question benchmark.
- The benchmark measures top-5 hit rate, not response quality
  or end-to-end answer accuracy.
- Reranking did not increase the measured hit rate beyond
  hybrid search in this experiment.
