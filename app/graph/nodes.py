from app.graph.state import GraphState
from app.rag.chains import generate_text, explain_concept

def router_node(state: GraphState):

    prompt = state.get("prompt", "").lower()
    
    explanation_keywords = ["explain", "what is", "how", "why", "meaning", "describe"]
    
    if any(keyword in prompt for keyword in explanation_keywords):
        mode = "explain"
    else:
        mode = "generate"
        
    return {"mode": mode}

def generate_node(state: GraphState):

    prompt = state.get("prompt", "")
    response = generate_text(prompt)
    return {"response": response}

def explain_node(state: GraphState):

    prompt = state.get("prompt", "")
    response = explain_concept(prompt)
    return {"response": response}

def response_node(state: GraphState):

    return state
