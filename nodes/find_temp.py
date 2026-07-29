from State import State

from llm import llm

from models import TempOutput

from prompts import TEMP_PROMPT


def find_temp_node(state: State):

    structured_llm = llm.with_structured_output(
        TempOutput
    )

    response = structured_llm.invoke(

        [

            ("system", TEMP_PROMPT),

            ("human", state["user_input"])

        ]

    )
    state["device"] = response.device

    state["temperature"] = response.temperature

    return state
