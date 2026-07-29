from langchain_openai import ChatOpenAI

llm = ChatOpenAI(

    base_url="http://10.0.38.50:50015/v1",
    api_key="EMPTY",

    model="@cf/google/gemma-4-26b-a4b-it",

    temperature=0
)
