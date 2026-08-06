from State import State

from llm import llm

from langchain_core.messages import AIMessage, SystemMessage
from prompts import CHAT_PROMPT
from logger import logger
def chat_node(state: State):
    try:
        messages = [
        SystemMessage(content=CHAT_PROMPT)
        ] + state["messages"]

        response = llm.invoke(messages)
        logger.log(
            "Chat response generated",
            name="Chat"
        )

        state["answer"] = response.content

        state["messages"].append(AIMessage(content=response.content))
        return state
    except Exception as e:
        logger.log(
            f"Chat generation failed: {e}",
            name="Chat",
            level="error"
        )

        raise
