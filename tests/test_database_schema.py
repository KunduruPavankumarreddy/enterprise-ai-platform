from app.database.schema import DatabaseSchema


schema_service = DatabaseSchema()

schema = schema_service.get_schema()

print("\nDATABASE SCHEMA:")
print(schema)

assert "customers" in schema

columns = schema["customers"]

column_names = [column["name"] for column in columns]

assert "id" in column_names
assert "name" in column_names
assert "email" in column_names

print("\nDatabase schema test passed.")