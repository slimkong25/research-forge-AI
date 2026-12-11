
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

from retrieval.schemas import EvidenceChunk


DB_PATH = Path("chroma_db")

class EvidenceStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(
            path=str(DB_PATH)
        )

        self.collection = self.client.get_or_create_collection(
            name="research_evidence"
        )

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

    def add_chunks(self, chunks: list[EvidenceChunk]):
        if not chunks:
            return

        documents = [chunk.text for chunk in chunks]

        embeddings = self.model.encode(
            documents
        ).tolist()

        ids = [chunk.chunk_id for chunk in chunks]

        metadatas = [
            {
                "paper_id": chunk.paper_id,
                "page_number": chunk.page_number,
                "chunk_index": chunk.chunk_index
            }
            for chunk in chunks
        ]

        self.collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

        print(f"Indexed {len(chunks)} evidence chunks.")

    def search(self, query: str, top_k: int = 5):
        query_embedding = self.model.encode(
            [query]
        ).tolist()

        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=top_k
        )

        return results
