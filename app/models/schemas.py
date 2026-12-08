from pydantic import BaseModel, Field


class DocumentChunk(BaseModel):
    chunk_id: str = Field(..., description="Unique deterministic ID, e.g., 'policy_p3_c0'")
    text: str = Field(..., min_length=10, description="Cleaned text content of the chunk")
    source_file: str = Field(..., description="Original PDF filename")
    page_number: int = Field(..., ge=1, description="1-indexed page number")
    chunk_index: int = Field(..., ge=0, description="Sequential index of chunk on that page")