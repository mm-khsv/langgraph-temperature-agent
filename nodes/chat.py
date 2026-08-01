from State import State

from llm import llm

from langchain_core.messages import AIMessage, SystemMessage
from prompts import CHAT_PROMPT

def chat_node(state: State):
    messages = [
    SystemMessage(content=CHAT_PROMPT)
    ] + state["messages"]

    response = llm.invoke(messages)

    state["answer"] = response.content

    state["messages"].append(AIMessage(content=response.content))
    return state
