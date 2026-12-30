# Day 8 - PDF Ingestion Pipeline

## Overview
This project extracts text and tables from PDF manuals, creates chunks, generates embeddings, and stores them in Qdrant for semantic search.

## Technologies
- Python
- PyMuPDF
- Sentence Transformers
- Qdrant
- NumPy

## Project Structure
- ingest/parser.py
- ingest/chunker.py
- ingest/embed_store.py
- pdfs/
- test_questions.py
- comparison.md
- requirements.txt

## Chunking Strategies
1. Fixed-size chunking with 500 characters and 100 characters overlap.
2. Heading-based chunking using numbered headings.

## Run the Project

Install dependencies:
pip install -r requirements.txt

Run ingestion:
python -m ingest.embed_store

Run evaluation:
python test_questions.py

## Results
- PDFs: 3
- Pages: 6
- Chunks stored: 47
- Fixed-size hit rate: 100%
- Heading-based hit rate: 100%

See comparison.md for detailed results.

## Evaluation Methodology

- Used the same 10 test questions for both chunking strategies.
- Retrieved the top 3 matching chunks for each question.
- Checked retrieved results against the expected document and keywords.
- Recorded the retrieval hit rate and average chunk size.
- Both strategies achieved 10/10 hits (100%).

