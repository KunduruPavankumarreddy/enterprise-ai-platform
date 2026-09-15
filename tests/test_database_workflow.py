from app.graph.workflow import build_workflow


graph = build_workflow()

initial_state = {
    "query": "Show me all customers",
    "plan": None,
    "research_result": None,
    "sql_query": None,
    "sql_result": None,
    "generated_code": None,
    "code_result": None,
    "review": None,
    "response": None,
    "messages": [],
    "current_step": 0,
    "completed_agents": [],
    "errors": [],
}

result = graph.invoke(initial_state)

print("\nPLAN:")
print(result["plan"])

print("\nCOMPLETED AGENTS:")
print(result["completed_agents"])

print("\nGENERATED SQL:")
print(result["sql_query"])

print("\nSQL RESULT:")
print(result["sql_result"])

assert "database" in result["completed_agents"]
assert result["sql_query"].strip().upper().startswith("SELECT")
assert result["sql_result"]["status"] == "success"

print("\nDatabase workflow test passed.")