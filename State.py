from typing_extensions import TypedDict
from typing import Optional
from langchain_core.messages import BaseMessage

class State(TypedDict):

    user_input: str

    intent: Optional[str]

    device: Optional[str]

    temperature: Optional[float]

    success: bool

    result: str

    answer: list

    messages: list[BaseMessage]