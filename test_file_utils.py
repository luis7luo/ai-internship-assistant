from io import BytesIO

from file_utils import extract_text_from_txt


class MockUploadedFile:
    """A minimal fake uploaded file for testing."""

    def __init__(self, content: bytes) -> None:
        self.content = content

    def getvalue(self) -> bytes:
        return self.content


def test_extract_text_from_txt() -> None:
    uploaded_file = MockUploadedFile(
        b"Python, SQL and Git"
    )

    result = extract_text_from_txt(uploaded_file)

    assert result == "Python, SQL and Git"


def test_extract_text_from_txt_with_utf8_content() -> None:
    uploaded_file = MockUploadedFile(
        "数据科学与 Python".encode("utf-8")
    )

    result = extract_text_from_txt(uploaded_file)

    assert result == "数据科学与 Python"


test_extract_text_from_txt()
test_extract_text_from_txt_with_utf8_content()

print("All TXT extraction tests passed.")