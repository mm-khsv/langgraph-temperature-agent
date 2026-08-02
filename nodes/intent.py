from State import State

from llm import llm

from models import IntentOutput

from prompts import INTENT_PROMPT

from langchain_core.messages import SystemMessage, HumanMessage


def intent_node(state: State):
    human_message = HumanMessage(content=state["user_input"])
    messages = [
        SystemMessage(content=INTENT_PROMPT),
        *state["messages"],
        human_message,
    ]

    structured_llm = llm.with_structured_output(IntentOutput)

    response = structured_llm.invoke(messages)

    return {
        "messages": [human_message],
        "intent": response.intent
    }