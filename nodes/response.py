from State import State

from llm import llm

from prompts import RESPONSE_PROMPT
from utils.response_context import build_response_context
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

def response_node(state: State):
    context = build_response_context(state)

    messages = [

        SystemMessage(content=RESPONSE_PROMPT),

        *state["messages"],

        HumanMessage(content=context),
    ]

    response = llm.invoke(messages)

    return {

        "answer": response.content,

        "messages": [

            AIMessage(content=response.content)

        ]

    }