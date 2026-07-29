from typing_extensions import TypedDict
from typing import Optional

class State(TypedDict):

    user_input: str

    intent: Optional[str]  #chat or set Time

    device: Optional[str] # fridge or freezer

    temperature: Optional[float]

    success: bool

    result: str

    answer: list