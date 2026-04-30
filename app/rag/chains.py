import os

def generate_text(prompt: str) -> str:

    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        try:
            from langchain_openai import ChatOpenAI
            from langchain_core.messages import HumanMessage
            llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
            response = llm.invoke([HumanMessage(content=f"Please generate a creative response for: {prompt}")])
            return response.content
        except Exception as e:
            return f"[Mock Generation Mode] (Note: OpenAI API failed, likely due to quota limit). Here is a simulated generated response for: '{prompt}'"
    
    return f"[Mock Generation Mode] You asked to generate something. Here is a simulated generated response for: '{prompt}'"

def explain_concept(prompt: str) -> str:

    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        try:
            from langchain_openai import ChatOpenAI
            from langchain_core.messages import HumanMessage
            llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
            response = llm.invoke([HumanMessage(content=f"Please explain this concept clearly: {prompt}")])
            return response.content
        except Exception as e:
            return f"[Mock Explanation Mode] (Note: OpenAI API failed, likely due to quota limit). Here is a simulated detailed explanation for: '{prompt}'"
    
    return f"[Mock Explanation Mode] You asked for an explanation. Here is a simulated detailed explanation for: '{prompt}'"
