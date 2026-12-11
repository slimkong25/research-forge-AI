
from retrieval.discovery import search_papers
from retrieval.downloader import download_paper
from retrieval.ingest import extract_pdf
from retrieval.chunking import chunk_pages
from retrieval.query_classifier import classify_query



def research_pipeline(query: str, limit: int = 10):

    print("\n[1] Classifying research question...")

    classification = classify_query(query)

    print("Category:", classification.category)
    print("Reason:", classification.reason)

    if classification.category != "academic":
        print("\nThis question will not be sent to academic paper discovery.")
        return []

    query = classification.research_query

    print("\n[2] Discovering research papers...")
    papers = search_papers(query, limit=limit)

    print(f"Found {len(papers)} papers.")

    results = []

    print("\n[2] Downloading and extracting papers...")

    for paper in papers:
        print(f"\nProcessing: {paper.title}")

        pdf_path = download_paper(paper)

        if pdf_path is None:
            print("No downloadable PDF. Skipping.")
            continue

        try:
            metadata, pages = extract_pdf(
                str(pdf_path),
                paper_id=paper.source_id
            )
            chunks = chunk_pages(pages)

            print(f"Created {len(chunks)} evidence chunks.")

            results.append({
                "paper": paper,
                "metadata": metadata,
                "pages": pages,
                "chunks": chunks
            })

            print(
                f"Extracted {len(pages)} pages successfully."
            )

        except Exception as error:
            print(f"Extraction failed: {error}")

    print("\n[3] Research pipeline complete.")
    print(f"Successfully processed {len(results)} papers.")

    return results
