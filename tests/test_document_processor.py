import pytest

from app.document_processor import (
    extract_text_from_pdf,
    split_text_into_chunks
)


def test_split_text_into_chunks():
    text = "A" * 1200

    chunks = split_text_into_chunks(
        text,
        chunk_size=500,
        chunk_overlap=50
    )

    assert len(chunks) == 3
    assert len(chunks[0]) == 500
    assert len(chunks[1]) == 500
    assert len(chunks[2]) == 300


def test_empty_text():
    result = split_text_into_chunks("")

    assert result == []


def test_invalid_chunk_size():
    with pytest.raises(ValueError):
        split_text_into_chunks("Hello", chunk_size=0)


def test_invalid_overlap():
    with pytest.raises(ValueError):
        split_text_into_chunks(
            "Hello",
            chunk_size=100,
            chunk_overlap=100
        )


def test_missing_pdf():
    with pytest.raises(FileNotFoundError):
        extract_text_from_pdf("missing.pdf")


def test_invalid_file_format(tmp_path):
    file_path = tmp_path / "document.txt"
    file_path.write_text("Sample content")

    with pytest.raises(ValueError):
        extract_text_from_pdf(str(file_path))
