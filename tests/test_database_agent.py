from app.agents.database import DatabaseAgent


agent = DatabaseAgent()


print("\n--- Natural Language Query ---")

result = agent.run("Show me all customers")

print("\nGENERATED SQL:")
print(result["sql"])

print("\nDATABASE RESULT:")
print(result["result"])

assert result["sql"].strip().upper().startswith("SELECT")
assert result["result"]["status"] == "success"


print("\n--- Empty Query ---")

try:
    agent.run("")
except ValueError as e:
    print(f"Caught expected error: {e}")


print("\n--- Validator Integration ---")

original_generate_sql = agent.generate_sql


def unsafe_sql(query: str) -> str:
    return "DELETE FROM customers WHERE id = 1"


agent.generate_sql = unsafe_sql

try:
    agent.run("Delete customer 1")
except ValueError as e:
    print(f"Caught expected validation error: {e}")
else:
    raise AssertionError("Unsafe SQL was not rejected.")

agent.generate_sql = original_generate_sql


print("\nDatabase agent test passed.")