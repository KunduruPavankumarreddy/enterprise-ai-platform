import re
from app.models.planner import PlannerOutput, AgentName, Tool


class PlanValidator:
    
    
    COMPUTATION_SIGNALS = {
        "calculate",
        "compute",
        "average",
        "percentage",
        "statistics",
        "statistical",
        "sum",
        "median",
        "standard deviation",
        "visualize",
        "visualization",
        "chart",
        "plot",
        "simulation",
        "execute python",
        "run code",
    }

    def validate_capabilities(self, plan: PlannerOutput, query: str) -> None:
        query_lower = query.lower()

        computation_requested = any(
            re.search(
                rf"(?<!\w){re.escape(signal)}(?!\w)",
                query_lower
            )
            for signal in self.COMPUTATION_SIGNALS
        )
         

        if AgentName.CODE in plan.execution_order and not computation_requested:
            raise ValueError(
                "Code agent selected, but the user did not request computation."
            )

    # Each agent's required capability
    AGENT_TOOL_MAP = {
        AgentName.RESEARCH: Tool.WEB_SEARCH,
        AgentName.DATABASE: Tool.SQL,
        AgentName.CODE: Tool.PYTHON,
    }

    def validate(self, plan: PlannerOutput, query: str) -> None:
        """
        Validate the structure and consistency of an execution plan.
        """
    
        self.validate_capabilities(plan, query)
        agents = plan.execution_order
        tools = plan.required_tools

        # Rule 1: No duplicate agents
        if len(agents) != len(set(agents)):
            raise ValueError("Duplicate agents found in execution_order.")

        # Rule 2: No duplicate tools
        if len(tools) != len(set(tools)):
            raise ValueError("Duplicate tools found in required_tools.")

        # Rule 3: Planner cannot execute itself
        if AgentName.PLANNER in agents:
            raise ValueError("Planner cannot appear in execution_order.")

        # Rule 4: Response must be the final agent
        if not agents or agents[-1] != AgentName.RESPONSE:
            raise ValueError("Response must be the final agent.")

        # Rule 5: Review must execute before response
        if AgentName.REVIEW not in agents:
            raise ValueError("Review agent is required.")

        if agents.index(AgentName.REVIEW) > agents.index(AgentName.RESPONSE):
            raise ValueError("Review must execute before response.")

        # Rule 6: Every execution agent must have its required tool
        for agent, required_tool in self.AGENT_TOOL_MAP.items():
            if agent in agents and required_tool not in tools:
                raise ValueError(
                    f"{agent.value} agent requires {required_tool.value} tool."
                )

        # Rule 7: Every tool must have its corresponding agent
        for agent, required_tool in self.AGENT_TOOL_MAP.items():
            if required_tool in tools and agent not in agents:
                raise ValueError(
                    f"{required_tool.value} tool requires {agent.value} agent."
                )

        return None
