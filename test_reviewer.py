from app.agents.reviewer import ReviewerAgent


def main():

    reviewer = ReviewerAgent()

    result = reviewer.run(
        "Monthly sales increased by 18% compared to last month."
    )

    print(result.model_dump_json(indent=4))


if __name__ == "__main__":
    main()