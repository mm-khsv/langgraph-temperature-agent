from State import State

from devices.device_manager import fridge

from logger import logger
def read_temperature_node(state: State):
    try:

        state["current_fridge_temperature"] = (
            fridge.get_temperature("fridge")
        )

        state["current_freezer_temperature"] = (
            fridge.get_temperature("freezer")
        )
        logger.log(
            f"Current temperatures: fridge={state['current_fridge_temperature']}, freezer={state['current_freezer_temperature']}",
            name="ReadTemp"
        )

        state["operation"] = "read_temperature"

        return state
    except Exception as e:

        logger.log(
            f"Failed to read temperatures: {e}",
            name="ReadTemp",
            level="error"
        )

    raise