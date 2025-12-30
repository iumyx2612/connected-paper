from typing import Optional, List
from pydantic import BaseModel, Field

from .type import BaseComponent


class PaperSections(BaseModel):
    introduction: str = Field(
        description="The content that indicates the introduction section of the paper"
    )
    abstract: str = Field(
        description="The content that indicates the abstract section of the paper"
    )
    related_works: Optional[str] = Field(
        default=None,
        description="The content that indicates the related works section of the paper"
    )
    method: str = Field(
        description="The content that indicate the method section of the paper"
    )


class IntroAbstract(BaseComponent):
    introduction: str = Field(
        description="The header that indicates the introduction section of the paper"
    )
    abstract: str = Field(
        description="The header that indicates the abstract section of the paper"
    )