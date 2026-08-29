import json
import time

import pika

from logger import logger
from graph import create_graph
from database.checkpointer import create_checkpointer
from rabbitmq import QUEUE_NAME, create_connection, setup_rabbitmq


def process_message(
    body,
    properties,
    method,
    channel,
    graph
):

    try:

        message = json.loads(body)

        logger.log(
            f"Message received: {message}",
            name="WORKER"
        )

        state = {
            "user_input": message["message"],
            "messages": [],
        }
        logger.log(
            "BEFORE graph.invoke",
            name="WORKER"
        )

        result = graph.invoke(
            state,
            config={
                "configurable": {
                    "thread_id": message["thread_id"]
                }
            }
        )

        logger.log(
            "AFTER graph.invoke",
            name="WORKER"
        )

        response = {
            "answer": result["answer"]
        }

        channel.basic_publish(
            exchange="",
            routing_key=properties.reply_to,
            properties=pika.BasicProperties(
                correlation_id=properties.correlation_id
            ),
            body=json.dumps(response)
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

        error_response = {
            "error": "Agent execution failed"
        }

        if properties.reply_to:

            channel.basic_publish(
                exchange="",
                routing_key=properties.reply_to,
                properties=pika.BasicProperties(
                    correlation_id=properties.correlation_id
                ),
                body=json.dumps(error_response)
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

        graph = create_graph(checkpointer)

        logger.log(
            "Graph created successfully",
            name="WORKER"
        )

        while True:

            connection = None

            try:

                connection = create_connection()

                channel = connection.channel()

                setup_rabbitmq(channel)

                channel.basic_qos(
                    prefetch_count=1
                )

                channel.basic_consume(
                    queue=QUEUE_NAME,
                    on_message_callback=lambda ch, method, properties, body:
                        process_message(
                            body,
                            properties,
                            method,
                            ch,
                            graph
                        )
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

                if connection and not connection.is_closed:
                    connection.close()

                time.sleep(5)


if __name__ == "__main__":
    main()