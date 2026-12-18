"""
Weather Assistant using Pydantic-AI and OpenWeatherMap API
This script creates a conversational agent that can respond to weather-related queries
using the OpenWeatherMap API and a OpenAI-hosted LLM model.
"""

# Allow nested async loops (useful for Jupyter or async environments)
import nest_asyncio
nest_asyncio.apply()

import os
import requests
from dotenv import load_dotenv
from pydantic import BaseModel
from pydantic_ai import Agent, RunContext
from pydantic_ai.settings import ModelSettings

load_dotenv()
weatherapi_kay = os.environ.get("weatherapi_kay")

# define the output schema of the tool using Pydantic
class WeatherForecast(BaseModel):
    location: str
    description: str
    temperature_celsius: float

# Create the AI agent using OpenAI model
weather_agent = Agent(
    model="openai:gpt-4o-mini",
    model_settings=ModelSettings(temperature=0.1),
    output_type=str,
    system_prompt=(
        "You are a helpful weather assistant." \
        "Use the 'get_weather_forecast' tool to find current weather conditions for any city" \
        "Provide clean and friendly answers."
    )
)

# Register a tool wit the agent to fetch real-time weather using OpenWeatherMap API
@weather_agent.tool
def get_weather_forecase(ctx: RunContext, city:str) -> WeatherForecast:
    """
    Tool: get_weather_forecast
    Description: Fetches current weather for a city using the OpenWeatherMap API.
    """
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': weatherapi_kay,
        'units': 'metric'
    }
    response = requests.get(url, params=params, timeout=10)
    res = response.json()

    if not response.ok:
        message = res.get("message", response.reason) if isinstance(res, dict) else response.reason
        raise RuntimeError(
            f"OpenWeatherMap API error ({response.status_code}): {message}"
        )

    try:
        location = res["name"]
        description = res["weather"][0]["description"]
        temperature_celsius = res["main"]["temp"]
    except (IndexError, KeyError, TypeError) as exc:
        raise ValueError("OpenWeatherMap returned an unexpected weather response.") from exc

    return WeatherForecast(
        location=location,
        description=description.capitalize(),
        temperature_celsius=temperature_celsius
    )

# run continuous user interaction loop
if __name__ == "__main__":
    print("🌦️  Weather Assistant is ready! Type 'exit' to quit.")
    print("-" * 50)
    while True:
        question = input("🌤️ Ask about the weather: ").strip()
        if question.lower() in {"exit", "quit", ""}:
            print("\n👋 Exiting weather assistant. Have a nice day!")
            break

        try:
            result = weather_agent.run_sync(question)
            print("\n📍 Forecast:", result.output)
        except Exception as e:
            print("⚠️ Error:", str(e))

        print("-" * 50)
