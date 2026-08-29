from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from logger import logger
from rabbitmq import publish_and_wait


app = FastAPI(
    title="Smart Refrigerator Agent"
)



class UserRequest(BaseModel):

    message: str
    thread_id: str = "test"



@app.post("/chat")
def chat(
    request_data: UserRequest
):

    logger.log(
        "New chat request received",
        name="API"
    )

    message = {
        "message": request_data.message,
        "thread_id": request_data.thread_id
    }

    try:

        logger.log(
            f"Sending message to RabbitMQ "
            f"(thread_id={request_data.thread_id})",
            name="API"
        )

        result = publish_and_wait(
            message
        )

        logger.log(
            "Response received from Worker",
            name="API"
        )

        if isinstance(result, dict) and "error" in result:

            raise HTTPException(
                status_code=500,
                detail=result["error"]
            )

        if not isinstance(result, dict) or "answer" not in result:

            logger.log(
                f"Invalid response received from Worker: {result}",
                name="API",
                level="error"
            )

            raise HTTPException(
                status_code=500,
                detail="Invalid response from agent"
            )

        return {
            "answer": result["answer"]
        }

    except TimeoutError:

        logger.log(
            "Worker response timeout",
            name="API",
            level="error"
        )

        raise HTTPException(
            status_code=504,
            detail="Agent processing timeout"
        )

    except HTTPException:

        raise

    except Exception as e:

        logger.log(
            f"RabbitMQ request failed: {e}",
            name="API",
            level="error"
        )

        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )