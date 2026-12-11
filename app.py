
import streamlit as st
from retrieval.discovery import search_papers

st.set_page_config(
    page_title="ResearchForge AI",
    page_icon="🔬",
    layout="wide"
)

st.title("🔬 ResearchForge AI")
st.caption("Your AI-powered academic research assistant")

st.divider()

st.subheader("Start a research project")

query = st.text_area(
    "What would you like to research?",
    placeholder="Example: How does RAG reduce hallucinations in LLMs?"
)

col1, col2 = st.columns(2)

with col1:
    paper_limit = st.slider(
        "Maximum papers to discover",
        min_value=5,
        max_value=30,
        value=10
    )

with col2:
    st.selectbox(
        "Research type",
        ["Literature Review", "Comparative Analysis", "Research Survey"]
    )

if st.button("🔍 Discover Research", type="primary"):
    if not query.strip():
        st.warning("Please enter a research question.")
    else:
        with st.spinner("Searching scholarly literature..."):
            try:
                papers = search_papers(query, limit=paper_limit)

                st.session_state["papers"] = papers
                st.session_state["research_query"] = query

            except Exception as error:
                st.error(f"Research discovery failed: {error}")

if "papers" in st.session_state:
    papers = st.session_state["papers"]

    st.divider()
    st.subheader(f"Discovered {len(papers)} papers")

    for index, paper in enumerate(papers, start=1):
        with st.expander(f"{index}. {paper.title}"):
            st.write("**Year:**", paper.publication_year)
            st.write("**Authors:**", ", ".join(paper.authors[:5]))
            st.write("**Citations:**", paper.cited_by_count)

            if paper.doi:
                st.write("**DOI:**", paper.doi)

            if paper.pdf_url:
                st.link_button("Open PDF", paper.pdf_url)

            elif paper.landing_page_url:
                st.link_button("Open paper", paper.landing_page_url)
