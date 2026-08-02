from State import State

def validate_temp_node(state: State):
    temp = state["temperature"]
    device = state["device"]
    state["operation"] = "set_temperature"

    if temp is None:

        state["success"] = False
        state["result"] = "temperature_missing"

        return state
    
    if device == "fridge":

        if 0 <= temp <= 7:
            state["success"] = True
            state["result"] = "valid"

        else:
            state["success"] = False
            state["result"] = "fridge_temperature_out_of_range"

    elif device == "freezer":

        if -24 <= temp <= -20:
            state["success"] = True
            state["result"] = "valid"

        else:
            state["success"] = False
            state["result"] = "freezer_temperature_out_of_range"

    elif device == "Not Defined":
        state["success"] = False
        state["result"] = "unknown_device"

    return state