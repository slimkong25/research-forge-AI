
from retrieval.schemas import PageContent, EvidenceChunk


def chunk_page(
    page: PageContent,
    chunk_size: int = 1000,
    overlap: int = 200
) -> list[EvidenceChunk]:

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid overlap")

    text = page.text.strip()

    if not text:
        return []

    chunks = []
    start = 0
    chunk_index = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunk_text = text[start:end].strip()

        if chunk_text:
            chunks.append(
                EvidenceChunk(
                    chunk_id=f"{page.paper_id}_p{page.page_number}_c{chunk_index}",
                    paper_id=page.paper_id,
                    page_number=page.page_number,
                    chunk_index=chunk_index,
                    text=chunk_text
                )
            )
            chunk_index += 1

        if end == len(text):
            break

        start = end - overlap

    return chunks


def chunk_pages(
    pages: list[PageContent],
    chunk_size: int = 1000,
    overlap: int = 200
) -> list[EvidenceChunk]:

    all_chunks = []

    for page in pages:
        all_chunks.extend(
            chunk_page(page, chunk_size, overlap)
        )

    return all_chunks
