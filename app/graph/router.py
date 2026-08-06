from langgraph.graph import END

from app.state.agent_state import AgentState


def route_next(state: AgentState):
    """
    Determine the next agent based on the planner's execution order.
    """

    execution_order = state["plan"].execution_order
    current_step = state["current_step"]

    if current_step >= len(execution_order):
        return END

    next_agent = execution_order[current_step]

    state["current_step"] += 1

    state["completed_agents"].append(
        next_agent.value
    )

    return next_agent.value