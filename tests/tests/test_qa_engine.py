from unittest.mock import MagicMock, patch

import pytest

from app.qa_engine import QAEngine


@patch("app.qa_engine.VectorStore")
def test_add_document(mock_vector_store):
    engine = QAEngine.__new__(QAEngine)
    engine.vector_store = mock_vector_store.return_value

    engine.add_document(["Sample document text"], "doc-123")

    engine.vector_store.add_documents.assert_called_once_with(
        ["Sample document text"],
        "doc-123"
    )


@patch("app.qa_engine.VectorStore")
def test_empty_question(mock_vector_store):
    engine = QAEngine.__new__(QAEngine)
    engine.vector_store = mock_vector_store.return_value
    engine.client = MagicMock()

    with pytest.raises(ValueError, match="Question cannot be empty"):
        engine.answer_question("")


@patch("app.qa_engine.VectorStore")
def test_missing_api_key(mock_vector_store):
    engine = QAEngine.__new__(QAEngine)
    engine.vector_store = mock_vector_store.return_value
    engine.client = None

    with pytest.raises(ValueError, match="GEMINI_API_KEY is not configured"):
        engine.answer_question("What is this document about?")
