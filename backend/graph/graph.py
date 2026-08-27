"""LangGraph orchestrator wiring for the migration pipeline.

classify_node -> convert_node -> judge_node -(retry, max 2)-> convert_node
                                      |
                                      v (pass)
                                  etl_node -> train_node -> END
"""
from langgraph.graph import StateGraph, END

from backend.graph.state import PipelineState
from backend.agents.classify_agent import classify_node
from backend.agents.conversion_agent import convert_node
from backend.agents.judge import judge_node, judge_route
from backend.agents.etl_agent import etl_node
from backend.agents.training_agent import training_node


def build_graph():
    graph = StateGraph(PipelineState)

    graph.add_node("classify_node", classify_node)
    graph.add_node("convert_node", convert_node)
    graph.add_node("judge_node", judge_node)
    graph.add_node("etl_node", etl_node)
    graph.add_node("train_node", training_node)

    graph.set_entry_point("classify_node")
    graph.add_edge("classify_node", "convert_node")
    graph.add_edge("convert_node", "judge_node")
    graph.add_conditional_edges(
        "judge_node", judge_route, {"convert_node": "convert_node", "etl_node": "etl_node"}
    )
    graph.add_edge("etl_node", "train_node")
    graph.add_edge("train_node", END)

    return graph.compile()


_compiled_graph = None


def get_graph():
    global _compiled_graph
    if _compiled_graph is None:
        _compiled_graph = build_graph()
    return _compiled_graph
