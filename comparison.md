# Day 8 - Ingestion Pipeline Comparison

## Dataset
- Customer Support Operations Manual
- Employee HR Policy Manual
- IT Security Policy Manual
- Total PDFs: 3
- Total pages: 6

## Strategy A - Fixed-size chunking
- Chunk size: 500 characters
- Overlap: 100 characters
- Total chunks: 23

## Strategy B - Heading-based chunking
- Splits content using numbered headings.
- Total chunks: 24

## Comparison Results

| Strategy | Hit Rate | Average Chunk Size |
|---|---:|---:|
| Fixed-size | 10/10 (100%) | 447.78 characters |
| Heading-based | 10/10 (100%) | 358.92 characters |

## Observations
1. Both strategies achieved 100% hit rate.
2. Heading-based chunking produced smaller average chunks.
3. Fixed-size chunking uses a consistent character limit and overlap.
4. Heading-based chunking preserves content grouped under numbered headings.

## Conclusion
Both strategies performed equally well on the 10 test questions. Heading-based chunking generated smaller average chunks while maintaining the same retrieval hit rate.
