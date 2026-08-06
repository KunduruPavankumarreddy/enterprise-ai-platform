from app.tools.registry import ToolRegistry

registry = ToolRegistry()

sql = registry.get("sql")

result = sql.execute(
    "SELECT * FROM customers"
)

print(result)