from State import State


def intent_router(state: State):

    if state["intent"] == "chat":
        return "chat"

    elif state["intent"] == "set_temp":
        return "find_temp"

    else:
        return "chat"

def temperature_router(state: State):

    if state["success"]:
        return "set_temperature"

    return "response"