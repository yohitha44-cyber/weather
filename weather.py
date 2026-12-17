import json
import os
import urllib.parse
import urllib.request
import urllib.error
from http.server import BaseHTTPRequestHandler


class handler(BaseHTTPRequestHandler):

    def do_GET(self):
        api_key = os.environ.get("OPENWEATHER_API_KEY")

        if not api_key:
            self.send_json(500, {"error": "API key is missing"})
            return

        params = urllib.parse.urlencode({
            "q": "Chennai",
            "appid": api_key,
            "units": "metric"
        })

        url = f"https://api.openweathermap.org/data/2.5/weather?{params}"

        try:
            with urllib.request.urlopen(url, timeout=15) as response:
                data = json.loads(response.read().decode("utf-8"))

            self.send_json(200, data)

        except urllib.error.HTTPError as e:
            self.send_json(e.code, {"error": "Weather API request failed"})
        except Exception:
            self.send_json(500, {"error": "Unable to fetch weather"})

    def send_json(self, status, data):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode("utf-8"))
