from io import BytesIO

from docx import Document

from file_utils import (
    extract_resume_text,
    extract_text_from_docx,
    extract_text_from_txt,
)


class MockUploadedFile:
    """A minimal fake uploaded file for testing."""

    def __init__(self, content: bytes, name: str) -> None:
        self.content = content
        self.name = name

    def getvalue(self) -> bytes:
        return self.content


def test_extract_text_from_txt() -> None:
    uploaded_file = MockUploadedFile(
    b"Python, SQL and Git",
    "resume.txt",
)

    result = extract_text_from_txt(uploaded_file)

    assert result == "Python, SQL and Git"


def test_extract_text_from_txt_with_utf8_content() -> None:
    uploaded_file = MockUploadedFile(
    "数据科学与 Python".encode("utf-8"),
    "resume.txt",
)

    result = extract_text_from_txt(uploaded_file)

    assert result == "数据科学与 Python"

def create_docx_bytes() -> bytes:
    """Create a small DOCX file in memory for testing."""
    document = Document()
    document.add_paragraph("Luis Luo")
    document.add_paragraph("Skills: Python, SQL and Git")

    file_buffer = BytesIO()
    document.save(file_buffer)

    return file_buffer.getvalue()


def test_extract_text_from_docx() -> None:
    uploaded_file = MockUploadedFile(
        create_docx_bytes(),
        "resume.docx",
    )

    result = extract_text_from_docx(uploaded_file)

    assert result == "Luis Luo\nSkills: Python, SQL and Git"


def test_extract_resume_text_from_txt() -> None:
    uploaded_file = MockUploadedFile(
        b"Python and SQL",
        "resume.txt",
    )

    result = extract_resume_text(uploaded_file)

    assert result == "Python and SQL"


def test_extract_resume_text_from_docx() -> None:
    uploaded_file = MockUploadedFile(
        create_docx_bytes(),
        "resume.docx",
    )

    result = extract_resume_text(uploaded_file)

    assert result == "Luis Luo\nSkills: Python, SQL and Git"


test_extract_text_from_txt()
test_extract_text_from_txt_with_utf8_content()
test_extract_text_from_docx()
test_extract_resume_text_from_txt()
test_extract_resume_text_from_docx()

print("All file extraction tests passed.")