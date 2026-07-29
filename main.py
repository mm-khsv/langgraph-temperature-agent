from graph import graph

state = {

    "user_input": "set the freezer to -22",

    "intent": None,

    "device": None,

    "temperature": None,

    "success": False,

    "result": "",

    "messages": []
}

result = graph.invoke(
    state,
    config={
        "configurable": {
            "thread_id": "test"
        }
    }
)


print(result["answer"])