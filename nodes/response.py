from State import State

from llm import llm

from prompts import RESPONSE_PROMPT
from utils.response_context import build_response_context
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)
from logger import logger

def response_node(state: State):
    try:
        context = build_response_context(state)

        messages = [

            SystemMessage(content=RESPONSE_PROMPT),

            *state["messages"],

            HumanMessage(content=context),
        ]

        response = llm.invoke(messages)
        logger.log(
            "Final response generated",
            name="Response"
        )

        return {

            "answer": response.content,

            "messages": [

                AIMessage(content=response.content)

            ]

        }
    except Exception as e:

        logger.log(
            f"Response generation failed: {e}",
            name="Response",
            level="error"
        )

        raise