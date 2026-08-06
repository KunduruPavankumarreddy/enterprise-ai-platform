from langgraph.graph import END, START, StateGraph

from app.agents.code import CodeAgent
from app.agents.database import DatabaseAgent
from app.agents.planner import PlannerAgent
from app.agents.research import ResearchAgent
from app.agents.response import ResponseAgent
from app.agents.reviewer import ReviewerAgent
from app.graph.router import get_next_agent
from app.state.agent_state import AgentState
from app.graph.router import route_next

planner = PlannerAgent()
research = ResearchAgent()
database = DatabaseAgent()
code = CodeAgent()
reviewer = ReviewerAgent()
response = ResponseAgent()


def planner_node(state: AgentState) -> AgentState:
    """
    Planner Node
    """

    plan = planner.run(state["query"])

    state["plan"] = plan

    return state


def research_node(state: AgentState) -> AgentState:
    """
    Research Node
    """

    result = research.run(state["query"])

    state["research_result"] = result

    return state


def database_node(state: AgentState) -> AgentState:
    """
    Database Node
    """

    sql_query = "SELECT * FROM customers;"

    result = database.run(sql_query)

    state["sql_query"] = sql_query
    state["sql_result"] = result

    return state


def code_node(state: AgentState) -> AgentState:
    """
    Code Node
    """

    generated_code = """
print("Generating visualization...")
"""

    result = code.run(generated_code)

    state["generated_code"] = generated_code
    state["code_result"] = result

    return state


def reviewer_node(state: AgentState) -> AgentState:
    """
    Reviewer Node
    """

    review = reviewer.run(str(state))

    state["review"] = review

    return state


def response_node(state: AgentState) -> AgentState:
    """
    Response Node
    """

    final_response = response.run(str(state))

    state["response"] = final_response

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