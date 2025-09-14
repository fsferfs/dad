from __future__ import annotations

from flask import Flask, jsonify, request, send_from_directory
from weather_agent import WeatherAgent, WeatherAgentError

app = Flask(__name__, static_folder="static", static_url_path="/static")
agent = WeatherAgent()


@app.get("/api/weather")
def api_weather():
    city = request.args.get("city", type=str)
    if not city:
        return jsonify({"error": "参数 city 必填"}), 400
    try:
        result = agent.query(city)
        return jsonify({
            "location": result.get("location"),
            "current": result.get("current"),
        })
    except WeatherAgentError as error:
        return jsonify({"error": str(error)}), 400


@app.get("/")
def index_page():
    return send_from_directory(app.static_folder, "index.html")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)

