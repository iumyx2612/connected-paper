from pydantic import BaseModel, Field


class PaperSectionState(BaseModel):
    abstract: str = Field(default="")
    introduction: str = Field(default="")
    method: str = Field(default="")