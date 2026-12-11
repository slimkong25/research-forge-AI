from retrieval.pipeline import research_pipeline


if __name__ == "__main__":
    question = input("Enter your research question: ")

    results = research_pipeline(
        question,
        limit=10
    )

    total_pages = sum(
        len(result["pages"])
        for result in results
    )

    total_chunks = sum(
        len(result["chunks"])
        for result in results
    )

    print("\n========== RESULTS ==========")
    print("Papers processed:", len(results))
    print("Total pages extracted:", total_pages)
    print("Total evidence chunks:", total_chunks)
    