from app.tools.registry import ToolRegistry


def main():

    registry = ToolRegistry()

    python_tool = registry.get("python")

    result = python_tool.execute(
        """
print("Hello Enterprise AI Platform")
"""
    )

    print(result)


if __name__ == "__main__":
    main()