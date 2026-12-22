from langgraph.types import Checkpointer

from src.core.state import Overallstate,WorkerState
from langgraph.graph import StateGraph,START,END
from src.nodes.evlaluator import evaluator_node
from src.nodes.genrator import genrator_node
from src.nodes.orchstartor import orchstartor_node
from src.nodes.router import route_after_evaluator,route_after_scanner
from src.nodes.email_builder import build_accept_email,build_reject_email
from src.nodes.scanner import scanner_node
from src.nodes.sender import send_email

worker_builder = StateGraph(WorkerState)
worker_builder.add_node("scanner", scanner_node)
worker_builder.add_node("generator", genrator_node)
worker_builder.add_node("evaluator", evaluator_node)
worker_builder.add_node("accepted_email_builder", build_accept_email)
worker_builder.add_node("rejected_email_builder", build_reject_email)


worker_builder.add_edge(START, "scanner")
worker_builder.add_conditional_edges(
    "scanner",
    route_after_scanner,
    {"generator": "generator", "rejection": "rejected_email_builder"},
)
worker_builder.add_edge("generator", "evaluator")
worker_builder.add_conditional_edges(
    "evaluator",
    route_after_evaluator,
    {"generator": "generator", "accepted_email": "accepted_email_builder"},
)
worker_builder.add_edge("accepted_email_builder", END)
worker_builder.add_edge("rejected_email_builder", END)

worker_subgraph = worker_builder.compile()

builder = StateGraph(Overallstate)
builder.add_node("process_cv", worker_subgraph)
builder.add_node("sender",send_email)

builder.add_conditional_edges(START, orchstartor_node, ["process_cv"])
builder.add_edge("process_cv", "sender")
builder.add_edge("sender",END)
def build_graph(checkpointer):
    return builder.compile(checkpointer=checkpointer)


