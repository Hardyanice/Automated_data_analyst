from langgraph import graph
from langgraph.graph import END, START, StateGraph

from graph.nodes.planner import planner_node

from graph.nodes.profiler import profiler_node

from graph.nodes.router import router_node

from graph.edges.routing import route_analysis

from graph.nodes.statistics_agent import statistics_agent_node

from graph.nodes.pandas_agent import pandas_agent_node

from graph.nodes.insight_agent import insight_synthesizer_node

from graph.nodes.evidence_agent import evidence_agent_node

from graph.nodes.insight_critic import insight_critic_node

from graph.nodes.report_generator import report_generator_node

from graph.state import AnalystState


def build_graph():
    graph = StateGraph(AnalystState)

    graph.add_node("planner", planner_node)
    graph.add_node("profiler", profiler_node) 
    graph.add_node("router", router_node)
    graph.add_node("pandas", pandas_agent_node)
    graph.add_node("statistics", statistics_agent_node)
    graph.add_node(
        "insight_synthesizer",
        insight_synthesizer_node,
    )
    graph.add_node(
        "evidence_agent",
        evidence_agent_node,
    )
    graph.add_node(
        "insight_critic",
        insight_critic_node,
    )
    graph.add_node(
    "report_generator",
    report_generator_node,
    )

    graph.add_edge(START, "profiler")
    graph.add_edge("profiler", "planner")
    graph.add_edge("planner", "router")
    graph.add_conditional_edges(
        "router", route_analysis,
        {
            "pandas": "pandas",
            "statistics": "statistics",
        },
    ) 
    graph.add_edge("pandas", "insight_synthesizer")
    graph.add_edge("statistics", "insight_synthesizer")
    graph.add_edge(
        "insight_synthesizer",
        "evidence_agent",
    )
    graph.add_edge(
        "evidence_agent",
        "insight_critic",
    )
    # Current end of the graph.
    graph.add_edge(
        "insight_critic",
        "report_generator",
    )
    graph.add_edge(
            "report_generator",
            END,
        )
    
    return graph.compile()


app = build_graph()