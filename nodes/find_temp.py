from State import State

from llm import llm

from models import TempOutput

from prompts import TEMP_PROMPT

from langchain_core.messages import SystemMessage,HumanMessage


def find_temp_node(state: State):
    messages = [
    SystemMessage(content=TEMP_PROMPT),
    *state["messages"],
    HumanMessage(content=state["user_input"])
    ]
    structured_llm = llm.with_structured_output(
        TempOutput
    )

    response = structured_llm.invoke(messages)
    return {
    "device": response.device,
    "temperature": response.temperature,
    }

