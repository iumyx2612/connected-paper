import re
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field, PrivateAttr

from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeResult
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest

from llama_index.core.base.llms.generic_utils import get_from_param_or_env


class AzureDocIntel(BaseModel):
    model: str = Field(
        default="prebuilt-layout",
        description="The AzureDocumentIntelligence model to use."
    )
    endpoint: Optional[str] = Field(
        default=None, description="The base URL for AzureDocumentIntelligence API."
    )
    api_key: Optional[str] = Field(default=None, description="The AzureDocumentIntelligence API key.")

    _client: Optional[DocumentIntelligenceClient] = PrivateAttr()

    def __init__(
            self,
            model: str = "prebuilt-layout",
            endpoint: Optional[str] = None,
            api_key: Optional[str] = None,
            client: Optional[DocumentIntelligenceClient] = None
    ) -> None:
        endpoint = get_from_param_or_env("end_point", endpoint, "AZURE_DOC_INTEL_ENDPOINT", "")
        api_key = get_from_param_or_env("api_key", api_key, "AZURE_DOC_INTEL_API_KEY", "")

        super().__init__(
            model=model,
            endpoint=endpoint,
            api_key=api_key
        )

        self._client = client

    def _get_client(self) -> DocumentIntelligenceClient:
        if self._client is None:
            self._client = DocumentIntelligenceClient(**self._get_credential_kwargs())
        return self._client

    def _get_credential_kwargs(self) -> Dict[str, Any]:
        return {
            "endpoint": self.endpoint,
            "credential": AzureKeyCredential(self.api_key)
        }

    def analyze_document(self,
                         url: Optional[str] = None,
                         file_path: Optional[str] = None) -> str:
        assert url is not None or file_path is not None, "Either url or file_path must be specified."

        bytes_source = None
        if file_path:
            bytes_source = open(file_path, 'rb').read()

        client = self._get_client()

        request = AnalyzeDocumentRequest(
            url_source=url,
            bytes_source=bytes_source
        )

        poller = client.begin_analyze_document(
            self.model,
            request,
            output_content_format="markdown"
        )
        result: AnalyzeResult = poller.result()
        markdown = result.content

        return markdown

    def post_process(self, markdown: str) -> str:
        # Remove figure
        def remove_figure_blocks(text: str) -> str:
            # Regex to remove <figure>...</figure> including multiline content
            pattern = r"<figure[\s\S]*?</figure>"
            cleaned = re.sub(pattern, "", text, flags=re.IGNORECASE)

            # Also remove extra blank lines created after removal
            cleaned = re.sub(r"\n{2,}", "\n", cleaned).strip()
            return cleaned

        def remove_page_break(text: str) -> str:
            # Remove all <!-- ... --> blocks, including multiline content
            pattern = r"<!--[\s\S]*?-->"
            cleaned = re.sub(pattern, "", text)

            # Remove extra blank lines created by removal
            cleaned = re.sub(r"\n{2,}", "\n", cleaned).strip()
            return cleaned

        def remove_table_blocks(text: str) -> str:
            # Regex to remove <table>...</table> including multiline content
            pattern = r"<table[\s\S]*?</table>"
            cleaned = re.sub(pattern, "", text, flags=re.IGNORECASE)

            # Also remove extra blank lines created after removal
            cleaned = re.sub(r"\n{2,}", "\n", cleaned).strip()
            return cleaned

        markdown = remove_figure_blocks(markdown)
        markdown = remove_page_break(markdown)
        markdown = remove_table_blocks(markdown)

        return markdown

    def run(self,
            url: Optional[str] = None,
            file_path: Optional[str] = None) -> str:
        initial_markdown = self.analyze_document(url, file_path)
        output = self.post_process(initial_markdown)

        return output
