from app.agents.code import CodeAgent
from app.agents.database import DatabaseAgent
from app.agents.planner import PlannerAgent
from app.agents.research import ResearchAgent
from app.agents.response import ResponseAgent
from app.agents.reviewer import ReviewerAgent


class AgentRegistry:
    """
    Creates and stores shared agent instances.
    """

    def __init__(self):
        self.planner = PlannerAgent()
        self.research = ResearchAgent()
        self.database = DatabaseAgent()
        self.code = CodeAgent()
        self.reviewer = ReviewerAgent()
        self.response = ResponseAgent()


agents = AgentRegistry()