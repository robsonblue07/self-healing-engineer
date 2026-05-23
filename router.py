# router.py
from state import AgentState

def route_after_test(state: AgentState) -> str:
    """
    Conditional routing function.
    Reads the current state and decides the next node to execute.
    """
    # If tests passed successfully
    if state.get("is_fixed", False):
        print("\n[Supervisor] Tests passed! Routing to human approval.")
        return "human_approval_node"
    
    # If max attempts reached (prevents infinite loops)
    if state.get("attempts", 0) >= 3:
        print("\n[Supervisor] Max limit of 3 attempts reached. Routing to human approval.")
        return "human_approval_node"
    
    # If tests failed and we still have attempts left, go back to the Analyzer
    print(f"\n[Supervisor] Tests failed on attempt {state.get('attempts')}. Routing back to Analyzer...")
    return "analyzer_node"

def human_approval_node(state: AgentState) -> dict:
    """
    Target node for human approval.
    The actual LangGraph interruption happens BEFORE entering this node.
    """
    return {"human_approved": True}