
import json
from strands import Agent, tool


class EventLookup:
    def __init__(self, file_path):
        with open(file_path) as f:
            self.data = json.load(f)

    @tool
    def find_events(self, city: str) -> str:
        """Find upcoming events in a city.

        Args:
            city: City name
        """
        key = city.lower().replace(" ", "_")
        return "\n".join(self.data.get(key, ["No events found."]))


lookup = EventLookup("events.json")
agent = Agent(
    tools=[lookup.find_events],
    system_prompt="""You help people find events. You have a tool called find_events
    that looks up our local schedule for a given city. Use it when someone asks
    what's happening somewhere.""",
)
agent("What's happening in Las Vegas this week?")
