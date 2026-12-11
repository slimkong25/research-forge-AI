import requests

from retrieval.schemas import PaperCandidate


OPENALEX_URL = "https://api.openalex.org/works"


def search_papers(query: str, limit: int = 10):
    params = {
        "search": query,
        "filter": "is_oa:true",
        "per-page": limit,
        "select": (
            "id,doi,title,publication_year,authorships,"
            "open_access,best_oa_location,cited_by_count"
        ),
    }

    response = requests.get(
        OPENALEX_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    results = response.json()["results"]
    papers = []

    for item in results:
        location = item.get("best_oa_location") or {}

        authors = [
            author["author"]["display_name"]
            for author in item.get("authorships", [])
            if author.get("author")
        ]

        paper = PaperCandidate(
            source_id=item["id"],
            title=item.get("title") or "Untitled",
            doi=item.get("doi"),
            publication_year=item.get("publication_year"),
            authors=authors,
            landing_page_url=location.get("landing_page_url"),
            pdf_url=location.get("pdf_url"),
            cited_by_count=item.get("cited_by_count") or 0,
        )

        papers.append(paper)

    return papers