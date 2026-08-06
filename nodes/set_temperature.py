from State import State

from devices.device_manager import fridge

from logger import logger

def set_temperature_node(state: State):
    try:
        success = fridge.set_temperature(
            state["device"],
            state["temperature"]
        )
        
        state["success"] = success
        state["current_fridge_temperature"] = fridge.get_temperature("fridge")
        state["current_freezer_temperature"] = fridge.get_temperature("freezer")


        if success:
            logger.log(
                f"{state['device']} temperature changed to {state['temperature']}",
                name="SetTemp"
            )
            state["result"] = (
                f"{state['device']} temperature "
                f"changed to {state['temperature']}"
            )

        else:
            logger.log(
                f"Failed to set temperature for device: {state['device']}",
                name="SetTemp",
                level="warning"
            )
            state["result"] = "Device not found"


        return state
    except Exception as e:

        logger.log(
            f"Temperature update failed: {e}",
            name="SetTemp",
            level="error"
        )

        raise