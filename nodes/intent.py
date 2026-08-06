from State import State

from llm import llm

from models import IntentOutput

from prompts import INTENT_PROMPT

from langchain_core.messages import SystemMessage, HumanMessage

from logger import logger

def intent_node(state: State):
    try:
        human_message = HumanMessage(content=state["user_input"])

        messages = [
            SystemMessage(content=INTENT_PROMPT),
            *state["messages"],
            human_message,
        ]

        structured_llm = llm.with_structured_output(IntentOutput)

        response = structured_llm.invoke(messages)

        logger.log(
            f"Intent detected: {response.intent}",
            name="Intent"
        )

        return {
            "messages": [human_message],
            "intent": response.intent
        }

    except Exception as e:

        logger.log(
            f"Intent detection failed: {e}",
            name="Intent",
            level="error"
        )

        raise