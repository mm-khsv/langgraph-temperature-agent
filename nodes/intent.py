from State import State

from llm import llm

from models import IntentOutput

from prompts import INTENT_PROMPT


def intent_node(state: State):

    structured_llm = llm.with_structured_output(IntentOutput)

    response = structured_llm.invoke(

        [

            ("system", INTENT_PROMPT),

            ("human", state["user_input"])

        ]

    )

    state["intent"] = response.intent

    return state
