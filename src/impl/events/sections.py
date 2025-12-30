from workflows.events import StopEvent, StartEvent
# from src.modules.events.type import StartEvent
from src.modules.schemas.sections import IntroAbstract


class SectionStartEvent(StartEvent):
    markdown: str

class SectionStopEvent(StopEvent):
    result: IntroAbstract