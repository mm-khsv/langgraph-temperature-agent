from graph import create_graph
from langgraph.checkpoint.memory import InMemorySaver

checkpointer = InMemorySaver()

graph = create_graph(checkpointer)

while True:
    user = input("You: ")

    if user == "exit":
        break

    state = {
        "user_input": user,

        "intent": None,

        "operation": None,

        "device": None,

        "temperature": None,
        
        "current_fridge_temperature": None,

        "current_freezer_temperature": None,

        "success": False,

        "result": ""

    }

    try:

        result = graph.invoke(
            state,
            config={
                "configurable": {
                    "thread_id": "test"
                }
            }
        )

        print(result["answer"])

    except Exception as e:

        print("Error:", e)