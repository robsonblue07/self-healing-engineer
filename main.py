# main.py
from graph import app
from langchain_core.messages import HumanMessage

def main():
    print("🚀 Starting Self-Healing AI Code Engineer...")
    
    # 1. Initial State Definition
    initial_state = {
        "messages": [
            HumanMessage(content="Please fix the bug in the calculator code.")
        ],
        "code_file_path": "calculator.py",
        "test_file_path": "test_calculator.py",
        "error_logs": "",
        "attempts": 0,
        "is_fixed": False,
        "human_approved": False
    }

    # 2. Thread Configuration (Required for Memory / Human-in-the-loop)
    config = {"configurable": {"thread_id": "portfolio_demo_1"}}

    # 3. Stream the graph execution
    print("\n--- GRAPH EXECUTION STARTED ---")
    for event in app.stream(initial_state, config=config):
        for node_name, node_state in event.items():
            print(f"\n✅ Finished node: {node_name}")
            
            # Print intermediate test results if coming from tester_node
            if node_name == "testador_node":
                print(f"Attempts so far: {node_state.get('attempts')}")
                print(f"Is fixed? {node_state.get('is_fixed')}")

    # 4. Human-in-the-Loop Interruption Handling
    # Get the current state of the graph to check if it's paused
    current_state = app.get_state(config)
    
    # If there is a 'next' node pending, it means we hit our interrupt_before
    if current_state.next:
        print("\n⏸️ GRAPH PAUSED: Waiting for Human Approval.")
        print(f"Next planned node: {current_state.next[0]}")
        
        user_input = input("\nDo you approve the changes and want to finish? (Y/N): ")
        
        if user_input.strip().lower() == 'y':
            print("\nResuming execution to finish the graph...")
            # Passing None as input resumes the graph from where it stopped
            app.invoke(None, config=config)
            print("🏁 Execution Completed Successfully!")
        else:
            print("\nExecution aborted by user.")
    else:
        print("\n🏁 Execution finished without pausing.")

if __name__ == "__main__":
    main()