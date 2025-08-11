from flask import Flask, render_template, request
from weather import get_weather
from waitress import serve

app = Flask(__name__)


@app.route("/")
@app.route("/index")
def index():
    return render_template("index.html")


@app.route("/weather", methods=["POST"])
def weather():
    city = request.form.get("city")
    if not city:
        city = "London"
    weather = get_weather(city)
    code = weather["cod"]

    if code != 200:
        return render_template("city-not-found.html")

    return render_template(
        "weather.html",
        title="Weather",
        city=city,
        status=weather["weather"][0]["description"].capitalize(),
        temperature=f"{weather['main']['temp']:.1f}°C",
        feels_like=f"{weather['main']['feels_like']:.1f}",
    )


if __name__ == "__main__":
    print("Starting server...")
    serve(app, host="0.0.0.0", port=8000)
