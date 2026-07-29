from State import State

from llm import llm

def chat_node(state: State):

    response = llm.invoke(

        state["user_input"]

    )

    state["answer"] = response.content

    return state
