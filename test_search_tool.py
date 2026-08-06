from app.tools.registry import ToolRegistry


def main():
    registry = ToolRegistry()

    search_tool = registry.get("web_search")

    result = search_tool.execute(
        "Latest AI engineering trends"
    )

    print(result)


if __name__ == "__main__":
    main()