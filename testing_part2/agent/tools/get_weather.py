import requests

def get_weather(city: str) -> str:
    """Get current weather for a city using Open-Meteo."""

    try:
        # 1. Find city coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_response = requests.get(
            geo_url,
            params={"name": city, "count": 1, "language": "en"},
            timeout=10
        )
        geo_response.raise_for_status()

        locations = geo_response.json().get("results", [])

        if not locations:
            return f"City not found: {city}"

        location = locations[0]
        latitude = location["latitude"]
        longitude = location["longitude"]

        # 2. Get weather data
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
                "timezone": "auto"
            },
            timeout=10
        )
        weather_response.raise_for_status()

        weather = weather_response.json()["current"]

        # 3. Format result
        return (
            f"Weather in {location['name']}, {location.get('country', '')}:\n"
            f"Temperature: {weather['temperature_2m']}°C\n"
            f"Feels like: {weather['apparent_temperature']}°C\n"
            f"Humidity: {weather['relative_humidity_2m']}%\n"
            f"Wind speed: {weather['wind_speed_10m']} km/h\n"
            f"Weather code: {weather['weather_code']}"
        )

    except requests.RequestException as e:
        return f"Weather API error: {e}"



definition = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get current weather conditions for a given city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "City name, e.g. Sofia, London or Berlin."
                }
            },
            "required": ["city"]
        }
    }
}