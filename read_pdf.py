from langchain_core.tools import tool
import io
import PyPDF2
import requests



import io
import requests
import PyPDF2


@tool
def read_pdf(url: str) -> str:
    """
    Read PDF from the given URL and extract its text.

    Args:
        url (str): URL of the PDF file (e.g., from arXiv)

    Returns:
        str: Extracted text from the PDF
    """
    try:
        # Step 1: Access the PDF with URL
        response = requests.get(url)
        response.raise_for_status()  # Raise error if request fails

        # Step 2: Convert to Bytes
        pdf_file = io.BytesIO(response.content)

        # Step 3: Read PDF with PyPDF2
        pdf_reader = PyPDF2.PdfReader(pdf_file)

        # Step 4: Extract text from each page
        all_text = ""
        for page_num, page in enumerate(pdf_reader.pages):
            text = page.extract_text()
            if text:  # check if text extraction worked
                all_text += f"\n\n--- Page {page_num+1} ---\n{text}"

        return all_text.strip()

    except Exception as e:
        return f"Error while extracting PDF: {e}"


 
