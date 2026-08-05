from contextlib import contextmanager

from langgraph.checkpoint.postgres import PostgresSaver

from database.config import DATABASE_URL


@contextmanager
def create_checkpointer():

    with PostgresSaver.from_conn_string(
        DATABASE_URL
    ) as checkpointer:

        checkpointer.setup()

        yield checkpointer