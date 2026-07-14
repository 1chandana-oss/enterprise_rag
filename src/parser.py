import fitz


def extract_text(pdf_path):
    """
    Extract text from a PDF using PyMuPDF.

    Args:
        pdf_path (str): Path to PDF

    Returns:
        str: Extracted text
    """

    document = fitz.open(pdf_path)

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text