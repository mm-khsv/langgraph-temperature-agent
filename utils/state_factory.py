from State import State


def create_initial_state(user_input: str) -> State:

    return {

        "user_input": user_input,

        "intent": None,

        "device": None,

        "temperature": None,

        "success": False,

        "result": "",

        "answer": "",

        "messages": []

    }