from typing import Annotated, TypedDict, List
from langgraph.graph import StateGraph, START, END
from ora_graph.nodes import chat_expert, social_broadcaster, supervisor

class AgentState(TypedDict):
    messages: Annotated[List[str], "The conversation history"]
    intent: str  # "debate", "broadcast", or "action"
    next_node: str
    is_authorized: bool  # Guardian Node result

workflow = StateGraph(AgentState)

# Nodes
workflow.add_node("supervisor", supervisor)
workflow.add_node("chat_expert", chat_expert)
workflow.add_node("social_broadcaster", social_broadcaster)

# Edges: The Supervisor decides where to route
workflow.add_edge(START, "supervisor")
workflow.add_conditional_edges(
    "supervisor",
    lambda state: state["next_node"],
    {
        "chat": "chat_expert",
        "social": "social_broadcaster",
        "end": END
    }
)

graph = workflow.compile()