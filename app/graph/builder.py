from langgraph.graph import StateGraph, END
from app.graph.state import GraphState
from app.graph.nodes import router_node, generate_node, explain_node, response_node

def route_decision(state: GraphState):

    return state.get("mode", "generate")

def build_graph():

    workflow = StateGraph(GraphState)
    
    workflow.add_node("analyze_prompt", router_node)
    workflow.add_node("generate", generate_node)
    workflow.add_node("explain", explain_node)
    workflow.add_node("response", response_node)
    
    workflow.set_entry_point("analyze_prompt")
    
    workflow.add_conditional_edges(
        "analyze_prompt",
        route_decision,
        {
            "generate": "generate",
            "explain": "explain"
        }
    )
    
    workflow.add_edge("generate", "response")
    workflow.add_edge("explain", "response")
    
    workflow.add_edge("response", END)
    
    return workflow.compile()

workflow_app = build_graph()
