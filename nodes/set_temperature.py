from State import State

from logger import logger


def set_temperature_node(state: State):

    try:

        device = state["device"]
        temperature = state["temperature"]

        if device == "fridge":

            state["current_fridge_temperature"] = temperature

        elif device == "freezer":

            state["current_freezer_temperature"] = temperature

        else:

            state["success"] = False
            state["result"] = "Device not found"

            logger.log(
                f"Failed to set temperature for device: {device}",
                name="SetTemp",
                level="warning"
            )

            return state

        state["success"] = True

        logger.log(
            f"{device} temperature changed to {temperature}",
            name="SetTemp"
        )

        state["result"] = (
            f"{device} temperature "
            f"changed to {temperature}"
        )

        return state

    except Exception as e:

        logger.log(
            f"Temperature update failed: {e}",
            name="SetTemp",
            level="error"
        )

        raise