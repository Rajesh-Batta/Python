from __future__ import annotations

import os
from typing import Any

from dotenv import load_dotenv
from flask import Flask, render_template, request

from weather_service import WeatherApiError, WeatherConfigError, get_current_weather


def create_app() -> Flask:
    load_dotenv()
    app = Flask(__name__)

    @app.route("/", methods=["GET", "POST"])
    def index() -> str:
        weather: dict[str, Any] | None = None
        error: str | None = None
        city = ""

        if request.method == "POST":
            raw_city = request.form.get("city", "")
            city = " ".join(raw_city.strip().split())

            if not city:
                error = "Please enter a city name."
            else:
                api_key = os.getenv("OPENWEATHER_API_KEY", "").strip()
                units = os.getenv("OPENWEATHER_UNITS", "imperial").strip() or "imperial"

                try:
                    weather = get_current_weather(city=city, api_key=api_key, units=units)
                except WeatherConfigError as exc:
                    error = str(exc)
                except WeatherApiError as exc:
                    error = str(exc)

        return render_template("index.html", weather=weather, error=error, city=city)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)