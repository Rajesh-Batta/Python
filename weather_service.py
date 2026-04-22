from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
ICON_URL_TEMPLATE = "https://openweathermap.org/img/wn/{icon}@2x.png"


class WeatherConfigError(Exception):
    pass


class WeatherApiError(Exception):
    pass


@dataclass(frozen=True)
class WeatherResult:
    city: str
    temperature: float
    feels_like: float
    description: str
    icon_url: str


def _friendly_api_error(status_code: int, payload: dict[str, Any]) -> str:
    message = str(payload.get("message", "")).strip().lower()
    if status_code == 404 or "city not found" in message:
        return "City not found. Please check the spelling and try again."
    if status_code == 401:
        return "Weather service authentication failed. Check your API key."
    return "Weather data is unavailable right now. Please try again shortly."


def get_current_weather(city: str, api_key: str, units: str = "imperial") -> dict[str, Any]:
    if not api_key:
        raise WeatherConfigError("Missing API key. Set OPENWEATHER_API_KEY in your environment.")

    params = {
        "q": city,
        "appid": api_key,
        "units": units,
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=8)
    except requests.Timeout as exc:
        raise WeatherApiError("Request timed out while contacting weather service.") from exc
    except requests.RequestException as exc:
        raise WeatherApiError("Unable to connect to weather service.") from exc

    if response.status_code != 200:
        payload: dict[str, Any] = {}
        try:
            payload = response.json()
        except ValueError:
            payload = {}
        raise WeatherApiError(_friendly_api_error(response.status_code, payload))

    try:
        data = response.json()
        weather_data = data["weather"][0]
        main_data = data["main"]
        icon_code = str(weather_data["icon"])

        result = WeatherResult(
            city=str(data.get("name", city)),
            temperature=float(main_data["temp"]),
            feels_like=float(main_data["feels_like"]),
            description=str(weather_data["description"]).capitalize(),
            icon_url=ICON_URL_TEMPLATE.format(icon=icon_code),
        )
    except (KeyError, IndexError, TypeError, ValueError) as exc:
        raise WeatherApiError("Received unexpected weather data format.") from exc

    return {
        "city": result.city,
        "temperature": result.temperature,
        "feels_like": result.feels_like,
        "description": result.description,
        "icon_url": result.icon_url,
        "units": units,
    }