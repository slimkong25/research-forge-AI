from retrieval.ingest import extract_pdf


def test_extract_pdf():
    metadata, pages = extract_pdf(
        "data/papers/original_rag.pdf"
    )

    assert metadata.total_pages > 0
    assert len(pages) == metadata.total_pages
    assert pages[0].page_number == 1
    assert pages[0].paper_id == "original_rag"