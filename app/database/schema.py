from sqlalchemy import inspect

from app.database.connection import engine


class DatabaseSchema:
    """
    Provides database schema information to agents.
    """

    def get_schema(self) -> dict[str, list[dict[str, str]]]:
        inspector = inspect(engine)

        schema = {}

        for table_name in inspector.get_table_names():
            columns = inspector.get_columns(table_name)

            schema[table_name] = [
                {
                    "name": column["name"],
                    "type": str(column["type"]),
                }
                for column in columns
            ]

        return schema