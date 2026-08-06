from langgraph.graph import END, START, StateGraph

from app.agents.code import CodeAgent
from app.agents.database import DatabaseAgent
from app.agents.planner import PlannerAgent
from app.agents.research import ResearchAgent
from app.agents.response import ResponseAgent
from app.agents.reviewer import ReviewerAgent
from app.graph.router import get_next_agent
from app.models import response
from app.state.agent_state import AgentState
from app.graph.router import route_next
from app.core.agents import agents


def planner_node(state: AgentState):

    state["plan"] = agents.planner.run(
        state["query"]
    )

    return state


def research_node(state: AgentState):

    state["research_result"] = agents.research.run(
        state["query"]
    )

    return state


def database_node(state: AgentState):

    sql = "SELECT * FROM customers"

    state["sql_query"] = sql

    state["sql_result"] = agents.database.run(sql)

    return state


def code_node(state: AgentState):

    code = """
print("Generating chart")
"""

    state["generated_code"] = code

    state["code_result"] = agents.code.run(code)

    return state


def reviewer_node(state: AgentState):

    state["review"] = agents.reviewer.run(
        str(state)
    )

    return state


def response_node(state: AgentState):

    state["response"] = agents.response.run(
        str(state)
    )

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
    workflow.add_conditional_edges("planner",route_next,)

    workflow.add_conditional_edges(
    "research",
    route_next,
    )

    workflow.add_conditional_edges(
    "database",
    route_next,
   )

    workflow.add_conditional_edges(
    "code",
    route_next, 
    )

    workflow.add_conditional_edges(
    "reviewer",
    route_next,
    )

    workflow.add_conditional_edges(
    "response",
    route_next,
    )

    return workflow.compile()