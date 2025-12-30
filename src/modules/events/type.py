from workflows.events import StartEvent as StartEv, StopEvent as StopEv
from src.modules.schemas.arxiv_result import ArxivResult


class StartEvent(StartEv):
    arxiv_result: ArxivResult
