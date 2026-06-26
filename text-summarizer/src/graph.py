from langgraph.graph import StateGraph, END       
from state import SummaryState
from nodes import receive_input, summarize, format_output

def build_graph():
    graph = StateGraph(SummaryState)

    #adding nodes
    graph.add_node("receive_input", receive_input)
    graph.add_node("summarize", summarize)
    graph.add_node("format_output", format_output)

    #add edges
    graph.set_entry_point("receive_input")
    graph.add_edge("receive_input", "summarize")
    graph.add_edge("summarize", "format_output")
    graph.add_edge("format_output", END)

    #compile
    return graph.compile()