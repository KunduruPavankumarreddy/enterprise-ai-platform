from app.graph.workflow import build_workflow


def main():

    app = build_workflow()

    query = input("Enter your query: ")

    initial_state = {
        "query": query,

        "plan": None,

        "research_result": None,

        "sql_query": None,
        "sql_result": None,

        "generated_code": None,
        "code_result": None,

        "review": None,

        "response": None,

        "current_step": 0,

        "completed_agents": [],

        "messages": [],

        "errors": [],
    }

    result = app.invoke(initial_state)

    print("\n========== Workflow Finished ==========\n")

    print("Completed Agents:")

    print(result["completed_agents"])

    print("\nFinal State:\n")

    print(result)


if __name__ == "__main__":
    main()