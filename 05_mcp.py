
from mcp import stdio_client, StdioServerParameters
from strands import Agent
from strands.tools.mcp import MCPClient
from strands_tools import file_read, shell

github = MCPClient(
    lambda: stdio_client(
        StdioServerParameters(
            command="npx", args=["-y", "@modelcontextprotocol/server-github"]
        )
    )
)

agent = Agent(
    tools=[file_read, shell, github],
    system_prompt="""You are a coding assistant with access to GitHub.
    You can search repositories, read issues, and explore code on GitHub.""",
)
agent("Find Strands agent framework on GitHub and summarize what it does.")
