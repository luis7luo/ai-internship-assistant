from io import BytesIO

from docx import Document
from pypdf import PdfReader


def extract_text_from_txt(uploaded_file) -> str:
    """Read and decode text from an uploaded TXT file."""
    try:
        file_bytes = uploaded_file.getvalue()
        return file_bytes.decode("utf-8")

    except UnicodeDecodeError as error:
        raise ValueError(
            "The TXT file must use UTF-8 encoding."
        ) from error


def extract_text_from_docx(uploaded_file) -> str:
    """Extract paragraph text from an uploaded DOCX file."""
    try:
        file_bytes = uploaded_file.getvalue()
        document = Document(BytesIO(file_bytes))

        paragraphs = [
            paragraph.text.strip()
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        ]

        return "\n".join(paragraphs)

    except Exception as error:
        raise ValueError(
            "The DOCX file could not be read."
        ) from error
    
def extract_text_from_pdf(uploaded_file) -> str:
    """Extract text from a text-based PDF file."""
    try:
        file_bytes = uploaded_file.getvalue()
        reader = PdfReader(BytesIO(file_bytes))

        page_texts = []

        for page in reader.pages:
            text = page.extract_text()

            if text and text.strip():
                page_texts.append(text.strip())

        extracted_text = "\n".join(page_texts)

        if not extracted_text:
            raise ValueError(
                "No readable text was found in the PDF. "
                "The file may be scanned or image-based."
            )

        return extracted_text

    except ValueError:
        raise

    except Exception as error:
        raise ValueError(
            "The PDF file could not be read."
        ) from error
    
def extract_resume_text(uploaded_file) -> str:
    """Extract resume text based on the uploaded file extension."""
    file_name = uploaded_file.name.lower()

    if file_name.endswith(".txt"):
        return extract_text_from_txt(uploaded_file)

    if file_name.endswith(".docx"):
        return extract_text_from_docx(uploaded_file)

    if file_name.endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)

    raise ValueError(
        "Unsupported file type. Please upload a TXT, DOCX or PDF file."
    )