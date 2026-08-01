from graph import graph

while True:
    user = input("You: ")

    if user == "exit":
        break

    state = {
        "user_input": user,

        "intent": None,

        "device": None,

        "temperature": None,

        "success": False,

        "result": ""

    }
    try:

        result = graph.invoke(
            state,
            config={
                "configurable":{
                    "thread_id":"test"
                }
            }
        )

        print(result["answer"])

    except Exception as e:

        print("Error:", e)