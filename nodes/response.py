
from State import State
from langchain_core.messages import SystemMessage, HumanMessage
from llm import llm
def response_node(state: State):

    messages = [
        SystemMessage(
            content="""
You are an assistant for a smart refrigerator.

Generate a friendly response for the user.

Use ONLY the information provided.
Do not invent anything.
"""
        ),
        HumanMessage(
            content=f"""
User Input: {state["user_input"]}

Intent: {state["intent"]}

Device: {state["device"]}

Temperature: {state["temperature"]}

Success: {state["success"]}

Result: {state["result"]}
"""
        )
    ]

    response = llm.invoke(messages)

    return {
        "answer": response.content
    }
