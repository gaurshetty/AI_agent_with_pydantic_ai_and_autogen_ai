# Weather Assistant

This project contains two Python examples of AI agents that answer weather questions using OpenAI models and the OpenWeatherMap current-weather API:

- `pydantic_ai.py` uses Pydantic AI and provides an interactive prompt for asking about different cities.
- `autogen_ai.py` uses AutoGen and runs a sample weather request for Paris.

Both agents call OpenWeatherMap for current conditions and report temperatures in Celsius.

## Requirements

- Python 3.10 or later
- An OpenAI API key
- An OpenWeatherMap API key
- The Python dependencies listed in `requirements.txt`
- Internet access to reach OpenAI and OpenWeatherMap

## Setup

Run these commands in PowerShell from the project directory:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Create a `.env` file from the example if you do not already have one:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and set your API keys:

```dotenv
OPENAI_API_KEY=your-openai-api-key
weatherapi_kay=your-openweathermap-api-key
```

`OPENAI_API_KEY` is used by the OpenAI model clients. The weather tool reads the OpenWeatherMap key from the variable named `weatherapi_kay` (spelling as shown). Keep `.env` private and do not commit real API keys.

## Run

### AutoGen example

```powershell
python .\autogen_ai.py
```

This runs the built-in Paris weather example.

### Pydantic AI example

The script file is currently named `pydantic_ai.py`, which conflicts with the installed `pydantic_ai` package it imports. Rename the script before running it:

```powershell
Rename-Item .\pydantic_ai.py .\pydantic_weather_agent.py
python .\pydantic_weather_agent.py
```

The Pydantic AI example then prompts for a city. Enter `exit`, `quit`, or a blank line to stop.
