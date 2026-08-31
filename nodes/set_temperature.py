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
            state["error"] = f"Device not found: {device}"

            logger.log(
                f"Failed to set temperature for device: {device}",
                name="SetTemp",
                level="warning"
            )

            return state

        state["success"] = True
        state["error"] = ""

        state["result"] = (
            f"{device} temperature changed to {temperature}"
        )

        logger.log(
            f"{device} temperature changed to {temperature}",
            name="SetTemp"
        )

        return state

    except Exception as e:

        state["success"] = False
        state["error"] = str(e)

        logger.log(
            f"Temperature update failed: {e}",
            name="SetTemp",
            level="error"
        )

        raise