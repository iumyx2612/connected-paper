from pydantic import Field
from src.modules.schemas.type import BaseComponent


class RAGTags(BaseComponent):
    indexing: bool = Field(
        default=False,
        description="The paper mentions about new indexing strategy or method for RAG. "
                    "In the indexing phase, the documents will be processed, segmented and transform "
                    "into Embeddings to be stored in a Vector Database"
    )
    retrieval: bool = Field(
        default=False,
        description="The paper mentions about new retrieval strategy or method for RAG. "
                    "Some key issues involve such as retrieval source, retrieval granularity, pre-processing "
                    "of retrieval or even query optimization method"
    )
    generation: bool = Field(
        default=False,
        description="The paper mentions about new LLM generation strategy. This means the paper suggest new "
                    "method to modify context after retrieval to the LLM"
    )


class IndexingTags(BaseComponent):
    chunking: bool = Field(
        default=False,
        description="The paper mentions about chunking strategy: method to split the document into chunks"
    )
    metadata: bool = Field(
        default=False,
        description="The paper mentions about metadata attachment method, can be used to filtered using this metadata, "
                    "limiting the scope of retrieval"
    )
    structural: bool = Field(
        default=False,
        description="The paper mentions "
    )