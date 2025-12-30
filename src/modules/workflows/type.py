from abc import abstractmethod
from workflows import Workflow
from llama_index.core.llms import LLM


class LLMWorkflow(Workflow):
    def __init__(
            self,
            llm: LLM,
            system_prompt: str,
            user_prompt: str,
            **kwargs
    ):
        super().__init__(**kwargs)
        self.llm = llm
        self.system_prompt = system_prompt
        self.user_prompt = user_prompt

    @abstractmethod
    def _format_system_prompt(self, **kwargs) -> dict:
        ...

    def _format_user_prompt(self, **kwargs) -> dict:
        ...