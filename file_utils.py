def extract_text_from_txt(uploaded_file) -> str:
    """Read and decode text from an uploaded TXT file."""
    try:
        file_bytes = uploaded_file.getvalue()
        return file_bytes.decode("utf-8")

    except UnicodeDecodeError as error:
        raise ValueError(
            "The TXT file must use UTF-8 encoding."
        ) from error