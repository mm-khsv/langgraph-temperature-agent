from State import State

from logger import logger


def validate_temp_node(state: State):

    temp = state["temperature"]
    device = state["device"]

    state["operation"] = "set_temperature"

    if temp is None:

        logger.log(
            "Temperature not provided",
            name="Validate",
            level="warning"
        )

        state["success"] = False
        state["result"] = "temperature_missing"
        state["error"] = "Temperature was not provided"

        return state

    if device == "fridge":

        if 0 <= temp <= 7:

            logger.log(
                "Temperature validation passed",
                name="Validate"
            )

            state["success"] = True
            state["result"] = "valid"
            state["error"] = ""

        else:

            logger.log(
                "Fridge temperature out of range",
                name="Validate",
                level="warning"
            )

            state["success"] = False
            state["result"] = "fridge_temperature_out_of_range"
            state["error"] = (
                f"Fridge temperature {temp} is out of range. "
                f"Allowed range: 0 to 7."
            )

    elif device == "freezer":

        if -24 <= temp <= -20:

            logger.log(
                "Temperature validation passed",
                name="Validate"
            )

            state["success"] = True
            state["result"] = "valid"
            state["error"] = ""

        else:

            logger.log(
                "Freezer temperature out of range",
                name="Validate",
                level="warning"
            )

            state["success"] = False
            state["result"] = "freezer_temperature_out_of_range"
            state["error"] = (
                f"Freezer temperature {temp} is out of range. "
                f"Allowed range: -24 to -20."
            )

    elif device == "Not Defined":

        logger.log(
            "Unknown device",
            name="Validate",
            level="warning"
        )

        state["success"] = False
        state["result"] = "unknown_device"
        state["error"] = "Device was not recognized."

    else:

        state["success"] = False
        state["result"] = "unknown_device"
        state["error"] = f"Unknown device: {device}"

    return state