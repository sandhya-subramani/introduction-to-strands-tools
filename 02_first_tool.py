
from strands import Agent
from strands_tools import file_read, shell

agent = Agent(tools=[file_read, shell])
agent("What files are in my current directory? Then read the README if there is one.")
