from fastapi import FastAPI, Request, HTTPException
from contextlib import asynccontextmanager
from pydantic import BaseModel
from logger import logger
from graph import create_graph
from utils.state_factory import create_initial_state
from database.checkpointer import create_checkpointer


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.log(
        "Application startup",
        name="API"
    )
    with create_checkpointer() as checkpointer:
        logger.log(
        "Checkpointer initialized",
        name="API"
        )
        app.state.graph = create_graph(
            checkpointer
        )
        logger.log(
        "Graph created successfully",
        name="API"
        )
        logger.log(
        "API is ready to receive requests",
        name="API"
        )
        yield

        logger.log(
            "Application shutdown",
            name="API"
        )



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
    logger.log(
    "New chat request received",
    name="API"
    )
    state = create_initial_state(
        request_data.message
    )

    try:
        logger.log(
        f"Invoking graph (thread_id={request_data.thread_id})",
        name="API"
        )
        result = request.app.state.graph.invoke(
            state,
            config={
                "configurable":{
                    "thread_id": request_data.thread_id
                }
            }
        )

        logger.log(
        "Graph execution completed",
        name="API"
        )
        logger.log(
        "Response sent successfully",
        name="API"
        )
        return {
            "answer": result["answer"]
        }


    except Exception as e:

        logger.log(
        f"Graph execution failed: {e}",
        name="API",
        level="error"
        )   

        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )