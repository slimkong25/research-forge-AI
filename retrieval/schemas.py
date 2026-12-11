from pydantic import BaseModel


class PageContent(BaseModel):
    paper_id: str
    page_number: int
    text: str


class PaperMetadata(BaseModel):
    paper_id: str
    title: str
    file_path: str
    total_pages: int


class PaperCandidate(BaseModel):
    source_id: str
    title: str
    doi: str | None = None
    publication_year: int | None = None
    authors: list[str] = []
    landing_page_url: str | None = None
    pdf_url: str | None = None
    cited_by_count: int = 0



class EvidenceChunk(BaseModel):
    chunk_id: str
    paper_id: str
    page_number: int
    chunk_number: int
    text: str
    start_char: int
    end_char: int


class EvidenceChunk(BaseModel):
    chunk_id: str
    paper_id: str
    page_number: int
    chunk_index: int
    text: str

class QueryClassification(BaseModel):
    category: str
    reason: str
    research_query: str