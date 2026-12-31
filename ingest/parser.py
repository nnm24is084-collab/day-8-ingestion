
import fitz
from pathlib import Path


def extract_pdf(pdf_path):
    """Extract text and tables from a PDF, page by page."""
    pdf_path = Path(pdf_path)
    document = fitz.open(pdf_path)

    extracted_data = []

    for page_number, page in enumerate(document, start=1):
        text = page.get_text("text")

        # Extract tables from the page
        tables = page.find_tables()
        table_text = ""

        for table in tables.tables:
            rows = table.extract()
            for row in rows:
                table_text += " | ".join(
                    str(cell) if cell is not None else ""
                    for cell in row
                ) + "\n"

        combined_text = text
        if table_text:
            combined_text += "\nTABLE DATA:\n" + table_text

        if combined_text.strip():
            extracted_data.append({
                "text": combined_text,
                "metadata": {
                    "source": pdf_path.name,
                    "page": page_number
                }
            })

    document.close()
    return extracted_data


def extract_all_pdfs(pdf_folder="pdfs"):
    """Extract content from every PDF in the folder."""
    all_data = []

    for pdf_path in Path(pdf_folder).glob("*.pdf"):
        print(f"Processing: {pdf_path.name}")

        pages = extract_pdf(pdf_path)
        all_data.extend(pages)

        print(f"Extracted {len(pages)} pages")

    return all_data


if __name__ == "__main__":
    data = extract_all_pdfs()

    print("\nTotal pages extracted:", len(data))

    for item in data:
        print("\nSource:", item["metadata"]["source"])
        print("Page:", item["metadata"]["page"])
        print("Text preview:", item["text"][:200])
