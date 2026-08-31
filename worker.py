import json
import time

import pika

from logger import logger
from graph import create_graph
from database.checkpointer import create_checkpointer
from rabbitmq import (
    QUEUE_NAME,
    create_connection,
    setup_rabbitmq
)


def get_temperature_snapshot(
    checkpointer,
    thread_id
):

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    checkpoint_tuple = checkpointer.get_tuple(
        config
    )

    # No previous state exists for this thread.
    if checkpoint_tuple is None:

        return {
            "fridge": 4,
            "freezer": -22
        }

    checkpoint_state = (
        checkpoint_tuple.checkpoint
        .get(
            "channel_values",
            {}
        )
    )

    fridge_temperature = (
        checkpoint_state.get(
            "current_fridge_temperature"
        )
    )

    freezer_temperature = (
        checkpoint_state.get(
            "current_freezer_temperature"
        )
    )

    if fridge_temperature is None:
        fridge_temperature = 4

    if freezer_temperature is None:
        freezer_temperature = -22

    return {
        "fridge": fridge_temperature,
        "freezer": freezer_temperature
    }


def process_message(
    body,
    properties,
    method,
    channel,
    graph,
    checkpointer
):

    before_temperature = None

    try:

        message = json.loads(
            body
        )

        request_id = message.get(
            "request_id"
        )

        thread_id = message[
            "thread_id"
        ]

        logger.log(
            f"Message received: {message}",
            name="WORKER"
        )


        before_temperature = (
            get_temperature_snapshot(
                checkpointer,
                thread_id
            )
        )

        logger.log(
            f"BEFORE temperature: "
            f"fridge={before_temperature['fridge']}, "
            f"freezer={before_temperature['freezer']}",
            name="WORKER"
        )


        state = {
            "user_input": message["message"],
            "messages": [],

            "success": True,

            "error": ""
        }

        logger.log(
            "BEFORE graph.invoke",
            name="WORKER"
        )



        result = graph.invoke(
            state,
            config={
                "configurable": {
                    "thread_id": thread_id
                }
            }
        )

        logger.log(
            "AFTER graph.invoke",
            name="WORKER"
        )



        after_fridge = result.get(
            "current_fridge_temperature"
        )

        after_freezer = result.get(
            "current_freezer_temperature"
        )


        # keep the previous temperature.
        if after_fridge is None:

            after_fridge = (
                before_temperature["fridge"]
            )

        if after_freezer is None:

            after_freezer = (
                before_temperature["freezer"]
            )

        after_temperature = {
            "fridge": after_fridge,
            "freezer": after_freezer
        }



        success = result.get(
            "success",
            True
        )

        error = result.get(
            "error",
            ""
        )


        if success:

            error = ""


        response = {
            "answer": result["answer"],

            "request_id": request_id,

            "before_temperature":
                before_temperature,

            "after_temperature":
                after_temperature,

            "success": success,

            "error": error
        }

        channel.basic_publish(
            exchange="",
            routing_key=properties.reply_to,
            properties=pika.BasicProperties(
                correlation_id=properties.correlation_id
            ),
            body=json.dumps(
                response
            )
        )

        logger.log(
            "Response sent to API",
            name="WORKER"
        )

        channel.basic_ack(
            delivery_tag=method.delivery_tag
        )

    except Exception as e:

        logger.log(
            f"Worker execution failed: {e}",
            name="WORKER",
            level="error"
        )

        # If the failure happened after we obtained
        after_temperature = before_temperature

        error_response = {
            "error": "Agent execution failed",

            "request_id": (
                message.get("request_id")
                if "message" in locals()
                else None
            ),

            "before_temperature":
                before_temperature,

            "after_temperature":
                after_temperature,

            "success": False,

            "agent_error": str(e)
        }

        if properties.reply_to:

            channel.basic_publish(
                exchange="",
                routing_key=properties.reply_to,
                properties=pika.BasicProperties(
                    correlation_id=properties.correlation_id
                ),
                body=json.dumps(
                    error_response
                )
            )

        channel.basic_ack(
            delivery_tag=method.delivery_tag
        )


def main():

    logger.log(
        "Worker starting",
        name="WORKER"
    )

    with create_checkpointer() as checkpointer:

        graph = create_graph(
            checkpointer
        )

        logger.log(
            "Graph created successfully",
            name="WORKER"
        )

        while True:

            connection = None

            try:

                connection = create_connection()

                channel = connection.channel()

                setup_rabbitmq(
                    channel
                )

                channel.basic_qos(
                    prefetch_count=1
                )


                def callback(
                    ch,
                    method,
                    properties,
                    body
                ):

                    process_message(
                        body,
                        properties,
                        method,
                        ch,
                        graph,
                        checkpointer
                    )

                channel.basic_consume(
                    queue=QUEUE_NAME,
                    on_message_callback=callback
                )

                logger.log(
                    "Worker is waiting for messages",
                    name="WORKER"
                )

                channel.start_consuming()

            except Exception as e:

                logger.log(
                    f"RabbitMQ connection/consumer failed: {e}",
                    name="WORKER",
                    level="error"
                )

                logger.log(
                    "Worker will reconnect in 5 seconds",
                    name="WORKER"
                )

                if (
                    connection
                    and not connection.is_closed
                ):

                    connection.close()

                time.sleep(
                    5
                )


if __name__ == "__main__":
    main()