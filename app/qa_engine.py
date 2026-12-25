import os

from google import genai
from app.vector_store import VectorStore


class QAEngine:

    def __init__(self):
        self.vector_store = VectorStore()

        api_key = os.getenv("GEMINI_API_KEY")

        self.client = genai.Client(api_key=api_key) if api_key else None

    def add_document(self, chunks, document_id):
        return self.vector_store.add_documents(
            chunks,
            document_id
        )

    def answer_question(self, question):
        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        if self.client is None:
            raise ValueError("GEMINI_API_KEY is not configured.")

        relevant_chunks = self.vector_store.search(
            question,
            n_results=3
        )

        if not relevant_chunks:
            return {
                "question": question,
                "answer": "No relevant information found in the uploaded documents.",
                "sources": []
            }

        context = "\n\n".join(relevant_chunks)

        prompt = f"""
You are a helpful document question-answering assistant.

Answer the user's question using ONLY the context below.

If the answer is not available in the context, clearly say:
"I could not find this information in the uploaded document."

Do not make up facts.

Context:
{context}

User question:
{question}

Answer:
"""

        response = self.client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        answer = response.text or "Unable to generate an answer."

        return {
            "question": question,
            "answer": answer,
            "sources": relevant_chunks
        }
