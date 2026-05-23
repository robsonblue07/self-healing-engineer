# graph.py
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from state import AgentState
from nodes import analyzer_node, developer_node, tester_node
from router import route_after_test, human_approval_node

# 1. Initialize the Graph with our State structure
workflow = StateGraph(AgentState)

# 2. Add Nodes to the Graph (Node Name, Python Function)
workflow.add_node("analyzer_node", analyzer_node)
workflow.add_node("developer_node", developer_node)
workflow.add_node("tester_node", tester_node)
workflow.add_node("human_approval_node", human_approval_node)

# 3. Set the starting point
workflow.set_entry_point("analyzer_node")

# 4. Define the standard linear edges
workflow.add_edge("analyzer_node", "developer_node")
workflow.add_edge("developer_node", "tester_node")

# 5. Define Conditional Edges (The Self-Healing Loop)
workflow.add_conditional_edges(
    "tester_node",       # Origin node
    route_after_test,    # Routing function
    {
        # Mapping: "Returned string from router" -> "Next Node"
        "human_approval_node": "human_approval_node",
        "analyzer_node": "analyzer_node"
    }
)

# 6. End the workflow after human approval
workflow.add_edge("human_approval_node", END)

# 7. Compile the Graph with a Checkpointer (Mandatory for Human-in-the-loop)
memory = MemorySaver()
app = workflow.compile(
    checkpointer=memory,
    interrupt_before=["human_approval_node"] # Pauses execution right before this node
)