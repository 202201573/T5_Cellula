from fastapi import APIRouter
from pydantic import BaseModel
from app.graph.builder import workflow_app

router = APIRouter()

class QueryRequest(BaseModel):
    prompt: str

class QueryResponse(BaseModel):
    mode: str
    response: str

@router.post("/query", response_model=QueryResponse)
def query_endpoint(req: QueryRequest):
    """
    Endpoint that accepts a prompt and returns the mode and final response.
    It executes the LangGraph workflow.
    """
    inputs = {"prompt": req.prompt}
    
    result = workflow_app.invoke(inputs)
    
    return QueryResponse(
        mode=result.get("mode", "unknown"),
        response=result.get("response", "No response generated.")
    )
