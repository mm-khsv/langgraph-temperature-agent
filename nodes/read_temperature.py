from State import State

from logger import logger


def read_temperature_node(state: State):

    try:

        fridge_temperature = state.get(
            "current_fridge_temperature"
        )

        freezer_temperature = state.get(
            "current_freezer_temperature"
        )

        if fridge_temperature is None:
            fridge_temperature = 4

        if freezer_temperature is None:
            freezer_temperature = -22

        state["current_fridge_temperature"] = (
            fridge_temperature
        )

        state["current_freezer_temperature"] = (
            freezer_temperature
        )

        state["operation"] = "read_temperature"

        state["success"] = True

        state["error"] = ""

        logger.log(
            f"Current temperatures: "
            f"fridge={fridge_temperature}, "
            f"freezer={freezer_temperature}",
            name="ReadTemp"
        )

        return state

    except Exception as e:

        state["success"] = False
        state["error"] = str(e)

        logger.log(
            f"Failed to read temperatures: {e}",
            name="ReadTemp",
            level="error"
        )

        raise