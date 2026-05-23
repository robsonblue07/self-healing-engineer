# Self-Healing AI Code Engineer 🤖🛠️

An autonomous AI agent built with **LangGraph**, **LangChain**, and **Python** that automatically detects bugs, rewrites code, and runs test validations in a cyclic self-healing workflow. 

This project demonstrates advanced LLM orchestration, including tool binding, conditional routing, and Human-in-the-Loop (HITL) memory state management.

## 🌟 Key Features

* **Self-Reflection Loop:** The agent analyzes failing Pytest logs, proposes a fix, rewrites the file, and tests again (up to a limit of 3 attempts to prevent infinite loops).
* **Human-in-the-Loop (HITL):** Uses LangGraph's `MemorySaver` to pause execution before finalizing, requiring human approval to proceed.
* **Tool Calling:** Empowers the LLM (OpenAI GPT-4o-mini) with native Python tools to read files, overwrite files, and execute shell subprocesses (Pytest).
* **Full Observability:** Integrated with LangSmith for deep tracing of LLM reasoning, token usage, and tool execution.

## 🏗️ Architecture (LangGraph State Machine)

The workflow consists of the following nodes:
1. **Analyzer Node:** Reads the current buggy code and error logs to formulate a strategy.
2. **Developer Node:** Executes the `rewrite_python_file` tool to apply the fix.
3. **Tester Node:** Executes the `run_pytest` tool to validate the fix.
4. **Conditional Router (Supervisor):** Decides whether to loop back to the Analyzer or route to human approval based on test success.

## 🚀 How to Run Locally

### 1. Clone the repository
```bash
git clone [https://github.com/robsonblue07/self-healing-engineer.git](https://github.com/robsonblue07/self-healing-engineer.git)
cd self-healing-engineer