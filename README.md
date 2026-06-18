# Introduction to Strands Tools

Tools are a fundamental building block of agentic applications. They enable agents to access external data, interact with APIs, execute actions, and connect to the systems they need to accomplish tasks.

This repository provides a practical introduction to building and using tools with the Strands Agents SDK. Through a collection of focused, beginner-friendly examples, you'll learn how to use built-in tools, create custom tools, combine multiple tools within a workflow, work with local data, and connect agents to external services using MCP.

Whether you're exploring Strands for the first time or looking for reference implementations of common tool patterns, these examples are designed to help you get started quickly and build a solid foundation for developing tool-enabled agents.

## What You'll Learn

* Create custom tools with the `@tool` decorator
* Use built-in tools such as file and shell operations
* Combine multiple tools to solve more complex tasks
* Build class-based tools backed by local data
* Connect agents to external systems with MCP
* Understand common patterns for tool development in Strands

## Examples

| File                 | Description                                        |
| -------------------- | -------------------------------------------------- |
| `01_hook.py`         | Build your first custom tool                       |
| `02_first_tool.py`   | Explore built-in file and shell tools              |
| `03_custom_tools.py` | Combine multiple custom tools in a single workflow |
| `04_class_tool.py`   | Create a class-based tool using local JSON data    |
| `05_mcp.py`          | Connect a Strands agent to GitHub using MCP        |

## Getting Started

Clone the repository:

```bash
git clone https://github.com/sandhya-subramani/introduction-to-strands-tools.git
cd introduction-to-strands-tools
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run any example:

```bash
python 01_hook.py
python 02_first_tool.py
python 03_custom_tools.py
python 04_class_tool.py
python 05_mcp.py
```

The examples are intentionally ordered from beginner to more advanced concepts, so it's recommended to work through them in sequence.

## Learn More

* [Strands Documentation](https://strandsagents.com/docs/)
* [Getting Started with Strands](https://strandsagents.com/docs/user-guide/quickstart/python/)
* [Tools Overview](https://strandsagents.com/docs/user-guide/concepts/tools/)
* [Creating Custom Tools](https://strandsagents.com/docs/user-guide/concepts/tools/custom-tools/)
* [MCP Tools](https://strandsagents.com/docs/user-guide/concepts/tools/mcp-tools/)
* [Strands Agents GitHub Repository](https://github.com/strands-agents/sdk-python)

## License

This project is licensed under the MIT License. See the LICENSE file for details.

