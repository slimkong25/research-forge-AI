from pathlib import Path
import pymupdf

from retrieval.schemas import PageContent, PaperMetadata


def extract_pdf(pdf_path: str, paper_id: str | None = None):
    path = Path(pdf_path)

    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("The file must be a PDF.")

    paper_id = paper_id or path.stem

    pages = []

    with pymupdf.open(path) as document:
        metadata = document.metadata or {}
        title = metadata.get("title") or path.stem

        for page_number, page in enumerate(document, start=1):
            text = page.get_text("text").strip()

            pages.append(
                PageContent(
                    paper_id=paper_id,
                    page_number=page_number,
                    text=text
                )
            )

        paper_metadata = PaperMetadata(
            paper_id=paper_id,
            title=title,
            file_path=str(path),
            total_pages=len(document)
        )

    return paper_metadata, pages