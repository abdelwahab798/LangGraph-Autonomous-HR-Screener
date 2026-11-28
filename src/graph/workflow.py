from src.core.state import overallstate,WorkerState
from langgraph.graph import StateGraph,START,END
from src.nodes.evlaluator import evaluator_node
from src.nodes.genrator import genrator_node
from src.nodes.orchstartor import orchstartor_node
from src.nodes.router import route_after_evaluator,route_after_scanner
from src.nodes.sender import accepted_email_node,rejection_email_node
from src.nodes.scanner import scanner_node

worker_builder = StateGraph(WorkerState)
worker_builder.add_node("scanner", scanner_node)
worker_builder.add_node("generator", genrator_node)
worker_builder.add_node("evaluator", evaluator_node)
worker_builder.add_node("accepted_email", accepted_email_node)
worker_builder.add_node("rejection_email", rejection_email_node)

worker_builder.add_edge(START, "scanner")
worker_builder.add_conditional_edges(
    "scanner",
    route_after_scanner,
    {"generator": "generator", "rejection": "rejection_email"},
)
worker_builder.add_edge("generator", "evaluator")
worker_builder.add_conditional_edges(
    "evaluator",
    route_after_evaluator,
    {"generator": "generator", "accepted_email": "accepted_email"},
)
worker_builder.add_edge("accepted_email", END)
worker_builder.add_edge("rejection_email", END)

worker_subgraph = worker_builder.compile()

# --- 2. بناء الـ Main Graph (بيوزع الـ CVs بالتوازي على الـ Subgraph) ---
builder = StateGraph(overallstate)
builder.add_node("process_cv", worker_subgraph)

builder.add_conditional_edges(START, orchstartor_node, ["process_cv"])
builder.add_edge("process_cv", END)

graph = builder.compile()


