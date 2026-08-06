from app.agents.research import ResearchAgent


def main():

    agent = ResearchAgent()

    result = agent.run(
        "Latest AI Engineering trends"
    )

    print(result)


if __name__ == "__main__":
    main()