from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage
from state import AgentState
from tools import read_python_file, rewrite_python_file, run_pytest
from config import setup_environment

# Initialize the model
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def analyzer_node(state: AgentState):
    """Reads the code and error logs, and plans a fix."""
    current_code = read_python_file.invoke(state["code_file_path"])
    logs = state.get("error_logs", "No errors recorded. This is the first attempt.")
    
    prompt = f"""You are a Senior AI Software Engineer.
Analyze the current code and the Pytest error.

CURRENT CODE:
{current_code}

PYTEST ERROR LOGS:
{logs}

Provide a concise technical analysis explaining WHY the code failed and how to fix it. Do not generate the code yet."""
    
    response = llm.invoke([SystemMessage(content=prompt)] + state["messages"])
    return {"messages": [response]}

def developer_node(state: AgentState):
    """Receives the analysis and rewrites the code."""
    llm_with_tools = llm.bind_tools([rewrite_python_file])
    
    prompt = """You are a Senior Software Developer.
Based on the analysis in the history, use the 'rewrite_python_file' tool to fix the code.
Ensure you pass the correct file path and the COMPLETE Python code."""
    
    response = llm_with_tools.invoke([SystemMessage(content=prompt)] + state["messages"])
    
    if response.tool_calls:
        for tool_call in response.tool_calls:
            if tool_call["name"] == "rewrite_python_file":
                rewrite_python_file.invoke(tool_call["args"])
                
    return {"messages": [response]}

def tester_node(state: AgentState):
    """Runs tests and updates metrics in the state."""
    print(f"\n[Tester] Running pytest on attempt {state.get('attempts', 0) + 1}...")
    test_result = run_pytest.invoke(state["test_file_path"])
    
    return {
        "error_logs": test_result["logs"],
        "is_fixed": test_result["success"],
        "attempts": state.get("attempts", 0) + 1
    }