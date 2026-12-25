
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer


class VectorStore:
    def __init__(self):
        self.db_path = Path("data/chroma_db")
        self.db_path.mkdir(parents=True, exist_ok=True)

        self.client = chromadb.PersistentClient(
            path=str(self.db_path)
        )

        self.collection = self.client.get_or_create_collection(
            name="knowledge_base"
        )

        self.embedding_model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    def add_documents(self, chunks, document_id):
        if not chunks:
            raise ValueError("No document chunks provided.")

        embeddings = self.embedding_model.encode(
            chunks
        ).tolist()

        ids = [
            f"{document_id}_{index}"
            for index in range(len(chunks))
        ]

        self.collection.upsert(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
            metadatas=[
                {"document_id": document_id}
                for _ in chunks
            ]
        )

        return len(chunks)

    def search(self, query, n_results=3):
        if not query or not query.strip():
            raise ValueError("Search query cannot be empty.")

        if self.collection.count() == 0:
            return []

        query_embedding = self.embedding_model.encode(
            [query]
        ).tolist()

        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=min(n_results, self.collection.count())
        )

        documents = results.get("documents", [[]])[0]

        return documents

