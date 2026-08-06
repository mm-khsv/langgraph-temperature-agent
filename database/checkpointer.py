from contextlib import contextmanager

from langgraph.checkpoint.postgres import PostgresSaver

from database.config import DATABASE_URL

from logger import logger

try:
    @contextmanager
    def create_checkpointer():
        logger.log(
        "Initializing PostgreSQL checkpointer",
        name="Database" 
        )
        with PostgresSaver.from_conn_string(
            DATABASE_URL
        ) as checkpointer:

            checkpointer.setup()
            logger.log(
            "PostgreSQL checkpointer initialized successfully",
            name="Database"
            )

            yield checkpointer
except Exception as e:
    logger.log(
        f"Failed to initialize PostgreSQL checkpointer: {e}",
        name="Database",
        level="error"
    )
    raise