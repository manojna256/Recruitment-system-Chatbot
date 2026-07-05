from langgraph.graph import StateGraph, END

from state import AgentState
from nodes import (
    load_jd_node,
    router_node,
    count_node,
    search_node,
    rewrite_jd_node,
    interview_questions_node,
    salary_node,
    confirm_shortlist_node,
    fallback_node,
)


# Create workflow
workflow = StateGraph(AgentState)

# Register all nodes
workflow.add_node("load_jd", load_jd_node)
workflow.add_node("router", router_node)
workflow.add_node("count", count_node)
workflow.add_node("search", search_node)
workflow.add_node("rewrite", rewrite_jd_node)
workflow.add_node("interview", interview_questions_node)
workflow.add_node("salary", salary_node)
workflow.add_node("confirm", confirm_shortlist_node)
workflow.add_node("fallback", fallback_node)

# Entry point
workflow.set_entry_point("load_jd")
workflow.add_edge("load_jd", "router")


def route(state: AgentState):
    return state["intent"]


# Conditional routing
workflow.add_conditional_edges(
    "router",
    route,
    {
        "count": "count",
        "search": "search",
        "rewrite": "rewrite",
        "interview": "interview",
        "salary": "salary",
        "confirm": "confirm",
        "unknown": "fallback",
    },
)

# End edges
workflow.add_edge("count", END)
workflow.add_edge("search", END)
workflow.add_edge("rewrite", END)
workflow.add_edge("interview", END)
workflow.add_edge("salary", END)
workflow.add_edge("confirm", END)
workflow.add_edge("fallback", END)

# Compile graph
graph = workflow.compile()