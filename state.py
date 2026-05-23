from typing import Annotated, TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    code_file_path: str
    test_file_path: str
    error_logs: str
    attempts: int
    is_fixed: bool
    human_approved: bool