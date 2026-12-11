from retrieval.query_classifier import classify_query

while True:
    question = input("\nAsk ResearchForge (or type exit): ")

    if question.lower() == "exit":
        break

    result = classify_query(question)

    print("\nCategory:", result.category)
    print("Reason:", result.reason)