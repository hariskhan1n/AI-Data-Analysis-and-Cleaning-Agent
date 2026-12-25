
from langgraph.graph import StateGraph, START, END

from app.state import AgentState

from app.nodes import (
    load_dataset_node,
    inspect_data_quality_node,
    understand_query_node,
    generate_cleaning_plan_node,
    human_approval_node,
    execute_cleaning_node,
    execute_analysis_node,
    generate_response_node
)


# 1. Create graph
builder = StateGraph(AgentState)


# 2. Register nodes
builder.add_node("load_dataset", load_dataset_node)
builder.add_node("inspect_data_quality", inspect_data_quality_node)
builder.add_node("understand_query", understand_query_node)
builder.add_node("generate_cleaning_plan", generate_cleaning_plan_node)
builder.add_node("human_approval", human_approval_node)
builder.add_node("execute_cleaning", execute_cleaning_node)
builder.add_node("execute_analysis", execute_analysis_node)
builder.add_node("generate_response", generate_response_node)


# 3. Define routing functions
def check_dataset(state):

    if state.get("error"):
        return "error"

    return "success"


def route_operation(state):

    operation = state.get("plan", {}).get("operation")

    if operation == "clean":
        return "clean"

    return "analysis"


def check_approval(state):

    if state.get("error"):
        return "response"

    if state.get("approval") == "yes":
        return "execute"

    return "response"


# 4. Connect nodes
builder.add_edge(START, "load_dataset")

builder.add_conditional_edges(
    "load_dataset",
    check_dataset,
    {
        "success": "inspect_data_quality",
        "error": "generate_response"
    }
)

builder.add_edge("inspect_data_quality", "understand_query")

builder.add_conditional_edges(
    "understand_query",
    route_operation,
    {
        "clean": "generate_cleaning_plan",
        "analysis": "execute_analysis"
    }
)

builder.add_edge(
    "generate_cleaning_plan",
    "human_approval"
)

builder.add_conditional_edges(
    "human_approval",
    check_approval,
    {
        "execute": "execute_cleaning",
        "response": "generate_response"
    }
)

builder.add_edge(
    "execute_cleaning",
    "generate_response"
)

builder.add_edge(
    "execute_analysis",
    "generate_response"
)

builder.add_edge(
    "generate_response",
    END
)


# 5. Compile graph
graph = builder.compile()
