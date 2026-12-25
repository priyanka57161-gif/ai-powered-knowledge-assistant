from app.vector_store import VectorStore


class QAEngine:

    def __init__(self):
        self.vector_store = VectorStore()

    def add_document(self, chunks, document_id):
        return self.vector_store.add_documents(
            chunks,
            document_id
        )

    def answer_question(self, question):
        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        relevant_chunks = self.vector_store.search(
            question,
            n_results=3
        )

        if not relevant_chunks:
            return {
                "question": question,
                "answer": "No relevant information found.",
                "sources": []
            }

        context = "\n\n".join(relevant_chunks)

        return {
            "question": question,
            "answer": (
                "Relevant information from your documents:\n\n"
                + context
            ),
            "sources": relevant_chunks
        }
