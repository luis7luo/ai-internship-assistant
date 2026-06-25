from io import BytesIO

from docx import Document
from pypdf import PdfWriter

from file_utils import (
    extract_resume_text,
    extract_text_from_docx,
    extract_text_from_pdf,
    extract_text_from_txt,
)


class MockUploadedFile:
    """A minimal fake uploaded file for testing."""

    def __init__(self, content: bytes, name: str) -> None:
        self.content = content
        self.name = name

    def getvalue(self) -> bytes:
        """Return the file content as bytes."""
        return self.content


def create_docx_bytes() -> bytes:
    """Create a small DOCX file in memory for testing."""
    document = Document()
    document.add_paragraph("Luis Luo")
    document.add_paragraph("Skills: Python, SQL and Git")

    file_buffer = BytesIO()
    document.save(file_buffer)

    return file_buffer.getvalue()


def create_empty_pdf_bytes() -> bytes:
    """Create a one-page PDF without readable text."""
    writer = PdfWriter()
    writer.add_blank_page(width=612, height=792)

    file_buffer = BytesIO()
    writer.write(file_buffer)

    return file_buffer.getvalue()


def test_extract_text_from_txt() -> None:
    """Test extracting English text from a TXT file."""
    uploaded_file = MockUploadedFile(
        b"Python, SQL and Git",
        "resume.txt",
    )

    result = extract_text_from_txt(uploaded_file)

    assert result == "Python, SQL and Git"


def test_extract_text_from_txt_with_utf8_content() -> None:
    """Test extracting UTF-8 Chinese and English text."""
    uploaded_file = MockUploadedFile(
        "数据科学与 Python".encode("utf-8"),
        "resume.txt",
    )

    result = extract_text_from_txt(uploaded_file)

    assert result == "数据科学与 Python"


def test_extract_text_from_txt_with_invalid_encoding() -> None:
    """Test that invalid UTF-8 content raises a clear error."""
    uploaded_file = MockUploadedFile(
        b"\xff\xfe\xfd",
        "resume.txt",
    )

    try:
        extract_text_from_txt(uploaded_file)

    except ValueError as error:
        assert "UTF-8" in str(error)

    else:
        raise AssertionError(
            "Expected ValueError for invalid UTF-8 content."
        )


def test_extract_text_from_docx() -> None:
    """Test extracting paragraph text from a DOCX file."""
    uploaded_file = MockUploadedFile(
        create_docx_bytes(),
        "resume.docx",
    )

    result = extract_text_from_docx(uploaded_file)

    assert result == "Luis Luo\nSkills: Python, SQL and Git"


def test_extract_resume_text_from_txt() -> None:
    """Test the unified extractor with a TXT file."""
    uploaded_file = MockUploadedFile(
        b"Python and SQL",
        "resume.txt",
    )

    result = extract_resume_text(uploaded_file)

    assert result == "Python and SQL"


def test_extract_resume_text_from_docx() -> None:
    """Test the unified extractor with a DOCX file."""
    uploaded_file = MockUploadedFile(
        create_docx_bytes(),
        "resume.docx",
    )

    result = extract_resume_text(uploaded_file)

    assert result == "Luis Luo\nSkills: Python, SQL and Git"


def test_extract_text_from_empty_pdf_raises_error() -> None:
    """Test that a PDF without readable text raises an error."""
    uploaded_file = MockUploadedFile(
        create_empty_pdf_bytes(),
        "resume.pdf",
    )

    try:
        extract_text_from_pdf(uploaded_file)

    except ValueError as error:
        assert "No readable text was found" in str(error)

    else:
        raise AssertionError(
            "Expected ValueError for a PDF without readable text."
        )


def test_extract_resume_text_rejects_unsupported_file() -> None:
    """Test that unsupported file types are rejected."""
    uploaded_file = MockUploadedFile(
        b"fake content",
        "resume.jpg",
    )

    try:
        extract_resume_text(uploaded_file)

    except ValueError as error:
        assert "Unsupported file type" in str(error)

    else:
        raise AssertionError(
            "Expected ValueError for an unsupported file type."
        )


test_extract_text_from_txt()
test_extract_text_from_txt_with_utf8_content()
test_extract_text_from_txt_with_invalid_encoding()
test_extract_text_from_docx()
test_extract_resume_text_from_txt()
test_extract_resume_text_from_docx()
test_extract_text_from_empty_pdf_raises_error()
test_extract_resume_text_rejects_unsupported_file()

print("All file extraction tests passed.")