from app.agents.database import DatabaseAgent


def main():
    agent = DatabaseAgent()

    result = agent.run(
        "SELECT * FROM customers;"
    )

    print(result)


if __name__ == "__main__":
    main()