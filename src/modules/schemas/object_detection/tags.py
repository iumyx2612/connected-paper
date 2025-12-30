from pydantic import Field
from src.modules.schemas.type import BaseComponent


class ObjectDetectionTags(BaseComponent):
    model: bool = Field(
        default=False,
        description="The paper mentions about new model or module architecture"
    )
    loss_function: bool = Field(
        default=False,
        description="The paper mentions about new loss function in Object Detection"
    )
