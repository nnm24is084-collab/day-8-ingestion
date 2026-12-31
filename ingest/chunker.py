
import re


def fixed_size_chunk(pages, chunk_size=500, overlap=100):
    """Strategy A: Fixed-size chunks with overlap."""
    chunks = []

    for page in pages:
        text = page["text"]
        start = 0

        while start < len(text):
            end = start + chunk_size
            chunk_text = text[start:end]

            if chunk_text.strip():
                chunks.append({
                    "text": chunk_text,
                    "metadata": page["metadata"].copy()
                })

            start += chunk_size - overlap

    return chunks


def heading_based_chunk(pages):
    """Strategy B: Split content using numbered headings."""
    chunks = []

    for page in pages:
        text = page["text"]

        # Find headings such as 1. Purpose and scope
        parts = re.split(
            r"(?m)(?=^\d+\.\s+[A-Z])",
            text
        )

        for part in parts:
            part = part.strip()

            if len(part) > 30:
                chunks.append({
                    "text": part,
                    "metadata": page["metadata"].copy()
                })

    return chunks


if __name__ == "__main__":
    from ingest.parser import extract_all_pdfs

    pages = extract_all_pdfs()

    strategy_a = fixed_size_chunk(pages)
    strategy_b = heading_based_chunk(pages)

    print("\nStrategy A - Fixed-size chunks:", len(strategy_a))
    print("Strategy B - Heading-based chunks:", len(strategy_b))

    print("\nStrategy A sample:")
    print(strategy_a[0]["text"][:200])

    print("\nStrategy B sample:")
    print(strategy_b[0]["text"][:200])
