from State import State

from llm import llm

from prompts import RESPONSE_PROMPT

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

def response_node(state: State):

    messages = [

        SystemMessage(content=RESPONSE_PROMPT),

        *state["messages"],

        HumanMessage(
            content=f"""
Operation Result

Device: {state["device"]}

Temperature: {state["temperature"]}

Success: {state["success"]}

Result: {state["result"]}
"""
        )
    ]

    response = llm.invoke(messages)

    return {

        "answer": response.content,

        "messages": [

            AIMessage(content=response.content)

        ]

    }