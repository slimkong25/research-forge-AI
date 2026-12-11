from retrieval.discovery import search_papers


papers = search_papers(
    "retrieval augmented generation hallucinations",
    limit=10
)

for index, paper in enumerate(papers, start=1):
    print(f"\n{index}. {paper.title}")
    print("Year:", paper.publication_year)
    print("Authors:", ", ".join(paper.authors[:3]))
    print("PDF:", paper.pdf_url)
    print("Citations:", paper.cited_by_count)