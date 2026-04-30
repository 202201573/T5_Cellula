from typing import TypedDict, Optional

class GraphState(TypedDict):

    prompt: str
    mode: Optional[str]
    response: Optional[str]
