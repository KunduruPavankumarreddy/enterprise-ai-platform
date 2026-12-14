from app.agents.response import ResponseAgent


def main():

    agent = ResponseAgent()

    result = agent.run(
        """
Monthly sales increased by 18%.

Top product:
Laptop

Revenue:
₹4.8 Million
"""
    )

    print(result.model_dump_json(indent=4))


if __name__ == "__main__":
    main() 