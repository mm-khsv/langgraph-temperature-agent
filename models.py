from typing import Literal
from pydantic import BaseModel


class IntentOutput(BaseModel):

    intent: Literal["chat", "set_temp"]


class TempOutput(BaseModel):

    device: Literal["fridge", "freezer"]

    temperature: float