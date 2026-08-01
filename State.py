from typing_extensions import TypedDict
from typing import Optional ,Annotated
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class State(TypedDict):

    user_input: str

    intent: Optional[str]

    device: Optional[str]

    temperature: Optional[float]

    success: bool

    result: str

    answer: str

    messages: Annotated[list[BaseMessage], add_messages]