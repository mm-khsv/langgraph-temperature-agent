from typing import Literal,Optional
from pydantic import BaseModel


class IntentOutput(BaseModel):

    intent: Literal["chat", "set_temp","get_temperature"]


class TempOutput(BaseModel):

    device: Literal["fridge", "freezer","Not Defined"]
    temperature: Optional[float] = None