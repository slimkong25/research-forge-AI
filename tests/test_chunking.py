
from retrieval.chunking import chunk_page
from retrieval.schemas import PageContent


def test_chunk_page():
    page = PageContent(
        paper_id="paper1",
        page_number=3,
        text="A" * 2500
    )

    chunks = chunk_page(page)

    assert len(chunks) == 3
    assert chunks[0].page_number == 3
    assert chunks[0].chunk_id == "paper1_p3_c0"
    assert len(chunks[0].text) == 1000
    assert len(chunks[1].text) == 1000
    assert len(chunks[2].text) == 900


def test_empty_page():
    page = PageContent(
        paper_id="paper1",
        page_number=1,
        text=""
    )

    assert chunk_page(page) == []
