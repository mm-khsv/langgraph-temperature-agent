from State import State

from llm import llm

from models import TempOutput

from prompts import TEMP_PROMPT

from langchain_core.messages import SystemMessage,HumanMessage

from logger import logger

def find_temp_node(state: State):
    try:
        messages = [
        SystemMessage(content=TEMP_PROMPT),
        *state["messages"],
        HumanMessage(content=state["user_input"])
        ]
        structured_llm = llm.with_structured_output(
            TempOutput
        )
        logger.log(
            "FindTemp: BEFORE LLM invoke",
            name="FindTemp"
        )
        response = structured_llm.invoke(messages)
        logger.log(
        f"Extracted device={response.device}, temperature={response.temperature}",
        name="FindTemp"
        )
        return {
        "device": response.device,
        "temperature": response.temperature,
        }
    except Exception as e:

        logger.log(
            f"Temperature extraction failed: {e}",
            name="FindTemp",
            level="error"
        )

        raise

