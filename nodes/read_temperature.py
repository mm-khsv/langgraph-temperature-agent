from State import State

from devices.device_manager import fridge


def read_temperature_node(state: State):

    state["current_fridge_temperature"] = (
        fridge.get_temperature("fridge")
    )

    state["current_freezer_temperature"] = (
        fridge.get_temperature("freezer")
    )

    state["operation"] = "read_temperature"

    return state