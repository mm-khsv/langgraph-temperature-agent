from State import State

from llm import llm

from langchain_core.messages import AIMessage


def chat_node(state: State):

    response = llm.invoke(state["messages"])

    state["answer"] = response.content

    state["messages"].append(AIMessage(content=response.content))

    return state
