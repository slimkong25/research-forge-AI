
from retrieval.downloader import download_paper
from retrieval.schemas import PaperCandidate


def test_download_without_pdf_url():
    paper = PaperCandidate(
        source_id="test-paper",
        title="Test Paper",
        pdf_url=None
    )

    result = download_paper(paper)

    assert result is None
