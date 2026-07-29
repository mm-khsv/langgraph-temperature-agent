from State import State


def intent_router(state: State):

    if state["intent"] == "chat":

        return "chat"

    return "find_temp"