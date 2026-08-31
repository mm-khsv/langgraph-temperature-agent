from typing_extensions import TypedDict
from typing import Optional ,Annotated
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class State(TypedDict):

    user_input: str

    intent: Optional[str]
    
    operation: Optional[str]

    device: Optional[str]

    temperature: Optional[float]

    current_fridge_temperature: Optional[float]

    current_freezer_temperature: Optional[float]

    success: bool

    error: str

    result: str

    answer: str

    messages: Annotated[list[BaseMessage], add_messages]