from typing import Optional, List
from pydantic import BaseModel, Field


class ArxivResult(BaseModel):
    title: str
    authors: List[str]
    pdf_url: str
    summary: str
    pdf_content: Optional[str] = None
