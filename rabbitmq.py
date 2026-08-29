import json
import os
import time
import uuid

import pika


RABBITMQ_HOST = os.getenv(
    "RABBITMQ_HOST",
    "rabbitmq"
)

RABBITMQ_USER = os.getenv(
    "RABBITMQ_USER",
    "fridge"
)

RABBITMQ_PASSWORD = os.getenv(
    "RABBITMQ_PASSWORD",
    "fridge_password"
)

QUEUE_NAME = "temperature_tasks"

EXCHANGE_NAME = "fridge_exchange"

ROUTING_KEY = "temperature"


def create_connection():

    credentials = pika.PlainCredentials(
        RABBITMQ_USER,
        RABBITMQ_PASSWORD
    )

    parameters = pika.ConnectionParameters(
        host=RABBITMQ_HOST,
        credentials=credentials,
        connection_attempts=1,
        socket_timeout=5
    )

    return pika.BlockingConnection(parameters)


def create_connection_with_retry(
    retries=3,
    delay=1
):

    last_exception = None

    for attempt in range(retries):

        try:

            return create_connection()

        except pika.exceptions.AMQPConnectionError as e:

            last_exception = e

            if attempt < retries - 1:

                time.sleep(
                    delay * (2 ** attempt)
                )

    raise last_exception


def setup_rabbitmq(channel):

    channel.exchange_declare(
        exchange=EXCHANGE_NAME,
        exchange_type="direct",
        durable=True
    )

    channel.queue_declare(
        queue=QUEUE_NAME,
        durable=True
    )

    channel.queue_bind(
        exchange=EXCHANGE_NAME,
        queue=QUEUE_NAME,
        routing_key=ROUTING_KEY
    )


def publish_message(message):

    connection = create_connection_with_retry()

    try:

        channel = connection.channel()

        setup_rabbitmq(channel)

        channel.basic_publish(
            exchange=EXCHANGE_NAME,
            routing_key=ROUTING_KEY,
            body=json.dumps(message)
        )

    finally:

        if not connection.is_closed:
            connection.close()


def publish_and_wait(message, timeout=30):

    connection = create_connection_with_retry()

    try:

        channel = connection.channel()

        setup_rabbitmq(channel)

        result = channel.queue_declare(
            queue="",
            exclusive=True
        )

        callback_queue = result.method.queue

        correlation_id = str(uuid.uuid4())

        channel.basic_publish(
            exchange=EXCHANGE_NAME,
            routing_key=ROUTING_KEY,
            properties=pika.BasicProperties(
                reply_to=callback_queue,
                correlation_id=correlation_id,
                content_type="application/json",
                delivery_mode=2,
                expiration="60000"
            ),
            body=json.dumps(message)
        )

        response = None

        for method, properties, body in channel.consume(
            callback_queue,
            inactivity_timeout=timeout,
            auto_ack=True
        ):

            if method is None:
                break

            if properties.correlation_id == correlation_id:

                response = json.loads(body)

                break

        channel.cancel()

        if response is None:

            raise TimeoutError(
                "Worker did not respond within the timeout"
            )

        return response

    finally:

        if not connection.is_closed:
            connection.close()