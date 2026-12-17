
import pymupdf


def extract_text_from_pdf(pdf_file):
    """
    Extract text from a PDF while preserving page numbers.
    """

    extracted_pages = []

    try:
        document = pymupdf.open(stream=pdf_file.read(), filetype="pdf")

        for page_number, page in enumerate(document, start=1):
            page_text = page.get_text("text")

            extracted_pages.append({
                "page": page_number,
                "text": page_text.strip()
            })

        document.close()

        return extracted_pages

    except Exception as error:
        raise ValueError(f"Could not process PDF: {error}")
