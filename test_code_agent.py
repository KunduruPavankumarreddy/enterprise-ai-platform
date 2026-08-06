from app.agents.code import CodeAgent


def main():

    agent = CodeAgent()

    result = agent.run(
        """
print("Hello AI Engineer")
"""
    )

    print(result)


if __name__ == "__main__":
    main()