
from pathlib import Path
import requests
import re

from retrieval.schemas import PaperCandidate


PAPERS_DIR = Path("data/papers")


def download_paper(paper: PaperCandidate) -> Path | None:
    if not paper.pdf_url:
        return None

    PAPERS_DIR.mkdir(parents=True, exist_ok=True)

    safe_name = re.sub(
        r"[^a-zA-Z0-9_-]",
        "_",
        paper.title
    )[:80]

    file_path = PAPERS_DIR / f"{safe_name}.pdf"

    if file_path.exists():
        return file_path

    try:
        response = requests.get(
            paper.pdf_url,
            timeout=60,
            headers={"User-Agent": "ResearchForgeAI/1.0"}
        )

        response.raise_for_status()

        content_type = response.headers.get(
            "Content-Type", ""
        ).lower()

        if "application/pdf" not in content_type:
            if not response.content.startswith(b"%PDF"):
                return None

        if not response.content.startswith(b"%PDF"):
            return None

        file_path.write_bytes(response.content)

        return file_path

    except requests.RequestException:
        return None
