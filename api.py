from fastapi import FastAPI, Request, HTTPException
from contextlib import asynccontextmanager
from pydantic import BaseModel

from graph import create_graph
from utils.state_factory import create_initial_state
from database.checkpointer import create_checkpointer


@asynccontextmanager
async def lifespan(app: FastAPI):

    with create_checkpointer() as checkpointer:

        app.state.graph = create_graph(
            checkpointer
        )

        yield



app = FastAPI(
    title="Smart Refrigerator Agent",
    lifespan=lifespan
)



class UserRequest(BaseModel):

    message: str
    thread_id: str = "test"



@app.post("/chat")
def chat(
    request_data: UserRequest,
    request: Request
):

    state = create_initial_state(
        request_data.message
    )

    try:

        result = request.app.state.graph.invoke(
            state,
            config={
                "configurable":{
                    "thread_id": request_data.thread_id
                }
            }
        )


        return {
            "answer": result["answer"]
        }


    except Exception as e:

        print(e)

        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )