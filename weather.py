import json
import os
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

from http.server import BaseHTTPRequestHandler

API_KEY = os.environ.get("OPENWEATHER_API_KEY", "")

def fetch_weather(city):
    if not API_KEY:
        return 500, {"error": "Server is missing OPENWEATHER_API_KEY. Add it in Vercel Environment Variables."}

    query = urlencode({"q": city, "appid": API_KEY, "units": "metric"})
    url = f"https://api.openweathermap.org/data/2.5/weather?{query}"
    req = Request(url, headers={"User-Agent": "WeatherForecastApp/1.0"})

    try:
        with urlopen(req, timeout=12) as response:
            current = json.loads(response.read().decode("utf-8"))

        forecast_query = urlencode({"q": city, "appid": API_KEY, "units": "metric"})
        forecast_url = f"https://api.openweathermap.org/data/2.5/forecast?{forecast_query}"
        forecast_req = Request(forecast_url, headers={"User-Agent": "WeatherForecastApp/1.0"})
        with urlopen(forecast_req, timeout=12) as response:
            forecast = json.loads(response.read().decode("utf-8"))

        daily = {}
        for item in forecast.get("list", []):
            date = item["dt_txt"].split(" ")[0]
            if date not in daily:
                daily[date] = {
                    "date": date,
                    "min": item["main"]["temp_min"],
                    "max": item["main"]["temp_max"],
                    "description": item["weather"][0]["description"],
                    "icon": item["weather"][0]["icon"],
                    "humidity": item["main"]["humidity"],
                }
            else:
                daily[date]["min"] = min(daily[date]["min"], item["main"]["temp_min"])
                daily[date]["max"] = max(daily[date]["max"], item["main"]["temp_max"])

        result = {
            "city": current["name"],
            "country": current["sys"].get("country", ""),
            "temperature": current["main"]["temp"],
            "feels_like": current["main"]["feels_like"],
            "humidity": current["main"]["humidity"],
            "wind_speed": current["wind"]["speed"],
            "description": current["weather"][0]["description"],
            "icon": current["weather"][0]["icon"],
            "forecast": list(daily.values())[:5],
        }
        return 200, result

    except HTTPError as exc:
        if exc.code == 404:
            return 404, {"error": "City not found. Check the spelling and try again."}
        if exc.code == 401:
            return 502, {"error": "Weather API rejected the key. Check your OpenWeather API key."}
        return 502, {"error": "Weather provider returned an error. Please try again."}
    except (URLError, TimeoutError):
        return 504, {"error": "Could not reach the weather provider. Please try again."}
    except (KeyError, ValueError, json.JSONDecodeError):
        return 502, {"error": "Unexpected response from the weather provider."}

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        from urllib.parse import urlparse, parse_qs
        params = parse_qs(urlparse(self.path).query)
        city = (params.get("city") or [""])[0].strip()

        if not city:
            status, payload = 400, {"error": "Please provide a city, for example /api/weather?city=London"}
        elif len(city) > 100:
            status, payload = 400, {"error": "City name is too long."}
        else:
            status, payload = fetch_weather(city)

        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "s-maxage=600, stale-while-revalidate=300")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)
