
from retrieval.pipeline import research_pipeline
from retrieval.vector_store import EvidenceStore


question = input("Enter your research question: ")

# Discover papers, download PDFs and extract evidence
results = research_pipeline(question, limit=10)

# Collect all evidence chunks
all_chunks = []

for result in results:
    all_chunks.extend(result["chunks"])

print(f"\nTotal chunks collected: {len(all_chunks)}")

# Store evidence in ChromaDB
store = EvidenceStore()
store.add_chunks(all_chunks)

print("\nResearch evidence successfully indexed!")
