from llama_index.core.prompts import ChatMessage
from llama_index.core.llms import LLM
from workflows import step, Context

from src.modules.workflows.type import LLMWorkflow
from src.modules.schemas.sections import IntroAbstract
from src.modules.schemas.state import PaperSectionState
from src.modules.prompts.sections import (
    INTRO_ABSTRACT_EXTRACTION_SYSTEM,
    INTRO_ABSTRACT_EXTRACTION_USER
)
from src.modules.utils import extract_headers, parse_json_markdown, extract_section
from ..events.sections import SectionStartEvent, SectionStopEvent


class IntroAbstractExtractionWorkflow(LLMWorkflow):
    def __init__(
            self,
            llm: LLM,
            system_prompt: str = INTRO_ABSTRACT_EXTRACTION_SYSTEM,
            user_prompt: str = INTRO_ABSTRACT_EXTRACTION_USER,
            **kwargs
    ):
        super().__init__(llm, system_prompt, user_prompt, **kwargs)

    def _format_system_prompt(self, **kwargs) -> dict:
        schema = IntroAbstract.model_json_schema()

        return {
            "schema": schema
        }

    def _format_user_prompt(self, headers: list[str]) -> dict:
        return {
            "headers": "\n".join(headers)
        }

    @step
    async def extract(self, ctx: Context[PaperSectionState], ev: SectionStartEvent) -> SectionStopEvent:
        markdown = ev.markdown

        headers = extract_headers(markdown)
        system_prompt = ChatMessage(
            content=self.system_prompt.format(**self._format_system_prompt()),
            role="system"
        )
        user_prompt = ChatMessage(
            content=self.user_prompt.format(**self._format_user_prompt(headers)),
            role="user"
        )

        response = await self.llm.achat([system_prompt, user_prompt])
        response = response.message.content

        result = parse_json_markdown(response)
        result = IntroAbstract.from_dict(result)

        abstract_section = extract_section(markdown, result.abstract)
        intro_section = extract_section(markdown, result.introduction)
        async with ctx.store.edit_state() as ctx_state:
            ctx_state.abstract = abstract_section
            ctx_state.introduction = intro_section

        return SectionStopEvent(result=result)
