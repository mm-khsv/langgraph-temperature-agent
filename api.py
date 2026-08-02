from fastapi import FastAPI
from pydantic import BaseModel
from utils.state_factory import create_initial_state
from graph import graph


app = FastAPI(
    title="Smart Refrigerator Agent"
)


class UserRequest(BaseModel):

    message: str

    thread_id: str = "test"


@app.post("/chat")
def chat(request: UserRequest):

    state = create_initial_state(
        request.message
    )


    result = graph.invoke(

        state,

        config={
            "configurable":{
                "thread_id":request.thread_id
            }
        }
    )


    return {
        "answer": result["answer"]
    }