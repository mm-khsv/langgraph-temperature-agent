from langgraph.graph import StateGraph

from langgraph.graph import START

from langgraph.graph import END

from State import State

from nodes.intent import intent_node

from nodes.find_temp import find_temp_node

from nodes.validate_temp import validate_temp_node

from nodes.chat import chat_node

from nodes.response import response_node

from routers import intent_router

from langgraph.checkpoint.memory import InMemorySaver

memory = InMemorySaver()

builder = StateGraph(State)

builder.add_node(
    "intent",
    intent_node
)
builder.add_node(
    "find_temp",
    find_temp_node
)

builder.add_node(
    "validate",
    validate_temp_node
)

builder.add_node(
    "chat",
    chat_node
)

builder.add_node(
    "response",
    response_node
)
builder.add_edge(
    START,
    "intent"
)
builder.add_conditional_edges(
    "intent",
    intent_router,
    {
        "chat": "chat",
        "find_temp": "find_temp",
    },
)
builder.add_edge(
    "find_temp",
    "validate"
)
builder.add_edge(
    "validate",
    "response"
)
builder.add_edge(
    "chat",
    END
)
builder.add_edge(
    "response",
    END
)
graph = builder.compile(
    checkpointer=memory
)


