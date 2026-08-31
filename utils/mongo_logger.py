import os

from datetime import datetime, timezone

from pymongo import MongoClient


class MongoRequestLogger:

    def __init__(self):

        username = os.getenv(
            "MONGO_USERNAME",
            "admin"
        )

        password = os.getenv(
            "MONGO_PASSWORD",
            "password"
        )

        host = os.getenv(
            "MONGO_HOST",
            "mongodb"
        )

        port = os.getenv(
            "MONGO_PORT",
            "27017"
        )

        database_name = os.getenv(
            "MONGO_DB",
            "fridge_agent"
        )

        self.client = MongoClient(
            f"mongodb://{username}:{password}"
            f"@{host}:{port}/"
            f"?authSource=admin"
        )

        self.db = self.client[
            database_name
        ]

        self.collection = self.db[
            "request_logs"
        ]

    def log_request(
        self,
        request_id,
        message,
        thread_id,
        status_code,
        duration_ms,
        before_temperature,
        after_temperature,
        success,
        error,
        response
    ):

        document = {

            "request_id": request_id,

            "timestamp": datetime.now(
                timezone.utc
            ),

            "thread_id": thread_id,

            "request": message,

            "before_temperature":
                before_temperature,

            "after_temperature":
                after_temperature,

            "success": success,

            "error": (
                error
                if not success
                else ""
            ),

            "response": response,

            "status_code": status_code,

            "duration_ms": duration_ms
        }

        self.collection.insert_one(
            document
        )


mongo_request_logger = MongoRequestLogger()