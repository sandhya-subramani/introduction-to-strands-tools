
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
        f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,wind_speed_10m,precipitation"
    ).json()
    current = data["current"]
    temp_f = round(current["temperature_2m"] * 9 / 5 + 32)
    wind = round(current["wind_speed_10m"] * 0.621)
    rain = current["precipitation"]
    return f"{city}: {temp_f}°F, wind {wind}mph, precipitation {rain}mm"


@tool
def clothing_recommendation(weather_summary: str) -> str:
    """Recommend what to wear based on a weather summary.

    Args:
        weather_summary: A description of current weather conditions
    """
    weather_lower = weather_summary.lower()
    if "below 40" in weather_lower or any(f"{t}°f" in weather_lower for t in range(0, 40)):
        outfit = "Heavy coat, gloves, warm hat"
    elif any(f"{t}°f" in weather_lower for t in range(40, 60)):
        outfit = "Sweater or light jacket"
    elif any(f"{t}°f" in weather_lower for t in range(60, 80)):
        outfit = "Light breathable clothes"
    else:
        outfit = "Shorts, t-shirt, sunscreen"

    if "precipitation" in weather_lower and "0mm" not in weather_lower and "0.0mm" not in weather_lower:
        outfit += " + umbrella"

    return outfit


agent = Agent(
    tools=[get_weather, clothing_recommendation],
    system_prompt="""You are a travel assistant. You have two tools:
    - get_weather: checks the current weather for a city
    - clothing_recommendation: takes a weather summary and suggests what to wear
    Always check the weather first, then use that info to recommend clothing.""",
)
agent("I'm heading to Las Vegas today. What should I wear?")
