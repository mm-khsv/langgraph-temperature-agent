from State import State

from devices.device_manager import fridge


def set_temperature_node(state: State):
    success = fridge.set_temperature(
        state["device"],
        state["temperature"]
    )
    
    state["success"] = success
    state["current_fridge_temperature"] = fridge.get_temperature("fridge")
    state["current_freezer_temperature"] = fridge.get_temperature("freezer")


    if success:

        state["result"] = (
            f"{state['device']} temperature "
            f"changed to {state['temperature']}"
        )

    else:

        state["result"] = "Device not found"


    return state