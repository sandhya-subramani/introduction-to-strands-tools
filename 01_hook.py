
from strands import Agent, tool
import requests

@tool
def get_weather(city: str) -> str:
    """Get the current weather for a city.

    Args:
        city: City name
    """
    geo = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1").json()
    lat, lon = geo["results"][0]["latitude"], geo["results"][0]["longitude"]
    data = requests.get(
        f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m"
    ).json()
    temp_f = round(data["current"]["temperature_2m"] * 9 / 5 + 32)
    return f"{city}: {temp_f}°F right now"



agent = Agent(tools = [get_weather])
agent("I'm flying to Las Vegas this month. What's the weather going to be like?")



