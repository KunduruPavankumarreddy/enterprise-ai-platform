from app.graph.workflow import build_workflow


def main():

    app = build_workflow()

    query = input("Enter your query: ")

    state = {
        "query": query,
        "plan": None,
        "research_result": None,
        "sql_query": None,
        "sql_result": None,
        "generated_code": None,
        "execution_result": None,
        "chart_path": None,
        "review": None,
        "confidence_score": None,
        "validation_score": None,
        "requires_human": False,
        "final_response": None,
        "messages": [],
    }

    result = app.invoke(state)

    print("\n========== PLAN ==========\n")

    print(result["plan"].model_dump_json(indent=4))


if __name__ == "__main__":
    main()