import re
import math
from collections import Counter


class VectorStore:
    def __init__(self):
        self.documents = []

    def add_documents(self, chunks, document_id):
        if not chunks:
            raise ValueError("No document chunks provided.")

        for index, chunk in enumerate(chunks):
            self.documents.append({
                "id": f"{document_id}_{index}",
                "document_id": document_id,
                "text": chunk
            })

        return len(chunks)

    def search(self, query, n_results=3):
        if not query or not query.strip():
            raise ValueError("Search query cannot be empty.")

        if not self.documents:
            return []

        def tokenize(text):
            return re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())

        query_words = tokenize(query)

        if not query_words:
            return []

        document_tokens = [
            tokenize(item["text"])
            for item in self.documents
        ]

        document_frequency = Counter()

        for words in document_tokens:
            document_frequency.update(set(words))

        total_documents = len(document_tokens)
        query_counts = Counter(query_words)
        scored_documents = []

        for item, words in zip(self.documents, document_tokens):
            word_counts = Counter(words)
            score = 0.0

            for word, query_count in query_counts.items():
                if word in word_counts:
                    idf = math.log(
                        1 + total_documents /
                        (1 + document_frequency[word])
                    )
                    score += (
                        query_count *
                        word_counts[word] *
                        idf
                    )

            if score > 0:
                scored_documents.append((score, item["text"]))

        scored_documents.sort(
            key=lambda item: item[0],
            reverse=True
        )

        return [
            text
            for score, text in scored_documents[:n_results]
        ]
