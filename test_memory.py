from app.memory.memory_service import MemoryService


def main():

    memory = MemoryService()

    memory.add_user_message(
        "Generate sales report"
    )

    memory.add_assistant_message(
        "Sales increased 18%"
    )

    memory.add_user_message(
        "Create a chart"
    )

    print(memory.get_history())


if __name__ == "__main__":
    main()