from State import State


def build_response_context(state: State) -> str:

    operation = state.get("operation")

    if operation == "set_temperature":

        return f"""
Operation:
Set Temperature

Requested Device:
{state.get("device")}

Requested Temperature:
{state.get("temperature")}

Operation Status:
Success: {state.get("success")}
Result: {state.get("result")}
"""

    elif operation == "read_temperature":

        return f"""
Operation:
Read Temperature

Current Device State

Fridge Temperature:
{state.get("current_fridge_temperature")}

Freezer Temperature:
{state.get("current_freezer_temperature")}
"""

    else:

        return f"""
Operation:
Unknown

Result:
{state.get("result")}
"""