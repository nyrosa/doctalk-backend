
import pymupdf


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract text from a PDF document.
    """

    document = pymupdf.open(file_path)

    extracted_text = ""

    for page_number, page in enumerate(document, start=1):
        text = page.get_text()

        extracted_text += f"\n--- Page {page_number} ---\n"
        extracted_text += text

    document.close()

    return extracted_text
