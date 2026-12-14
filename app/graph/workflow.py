from langgraph.graph import END, START, StateGraph
from app.state.agent_state import AgentState
from app.graph.router import route_next
from app.core.agents import agents

ROUTE_MAP = {
    "research": "research",
    "database": "database",
    "code": "code",
    "review": "reviewer",
    "response": "response",
}


def planner_node(state: AgentState):

    state["plan"] = agents.planner.run(
        state["query"]
    )

    return state


def research_node(state: AgentState):

    state["research_result"] = agents.research.run(
        state["query"]
    )
    state["completed_agents"].append("research")
    state["current_step"] += 1
    
    return state


def database_node(state: AgentState):

    result = agents.database.run(
        state["query"]
    )

    state["sql_query"] = result["sql"]
    state["sql_result"] = result["result"]

    state["completed_agents"].append("database")
    state["current_step"] += 1

    return state



def code_node(state: AgentState):
    context = {
        "research_result": state.get("research_result"),
        "sql_query": state.get("sql_query"),
        "sql_result": state.get("sql_result"),
    }

    result = agents.code.run(
        query=state["query"],
        context=str(context),
    )

    state["generated_code"] = result["code"]
    state["code_result"] = result["execution"]

    state["completed_agents"].append("code")
    state["current_step"] += 1

    return state



def reviewer_node(state: AgentState):
    state["review"] = agents.reviewer.run(
        str(state)
    )

    state["completed_agents"].append("review")
    state["current_step"] += 1

    return state

def response_node(state: AgentState):
    state["response"] = agents.response.run(
        str(state)
    )

    state["completed_agents"].append("response")
    state["current_step"] += 1

    return state


def build_workflow():
    """
    Build LangGraph Workflow
    """

    workflow = StateGraph(AgentState)

    # Register Nodes
    workflow.add_node("planner", planner_node)
    workflow.add_node("research", research_node)
    workflow.add_node("database", database_node)
    workflow.add_node("code", code_node)
    workflow.add_node("reviewer", reviewer_node)
    workflow.add_node("response", response_node)

    # Flow
    workflow.add_edge(START, "planner")

    workflow.add_conditional_edges(
        "planner",
        route_next,
        path_map=ROUTE_MAP,
    )

    workflow.add_conditional_edges(
        "research",
        route_next,
        path_map=ROUTE_MAP,
    )

    workflow.add_conditional_edges(
        "database",
        route_next,
        path_map=ROUTE_MAP,
    )

    workflow.add_conditional_edges(
        "code",
        route_next,
        path_map=ROUTE_MAP,
    )

    workflow.add_conditional_edges(
        "reviewer",
        route_next,
        path_map=ROUTE_MAP,
    )
    
    workflow.add_edge("response", END)

    return workflow.compile()