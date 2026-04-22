# Flask City Weather App

Simple Flask app where a user enters a city and gets current weather with an icon from OpenWeatherMap.

## Prerequisites

- Python 3.10+
- OpenWeatherMap API key

## Setup

1. Create a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Create `.env` from `.env.example` and set your API key:

   ```text
   OPENWEATHER_API_KEY=your_real_key
   OPENWEATHER_UNITS=imperial
   ```

## Run

```powershell
python app.py
```

Open http://127.0.0.1:5000 in your browser.

## Notes

- If the city is invalid, the app shows a friendly error.
- If the API key is missing, the app shows a configuration error.
- Timeout and network failures are handled with clear messages.