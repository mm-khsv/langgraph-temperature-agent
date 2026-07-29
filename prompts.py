INTENT_PROMPT = """
You are an intent classifier.

Return only:

chat
or

set_temp
"""


TEMP_PROMPT = """
Extract:

device
temperature

Return JSON only.
"""