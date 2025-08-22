from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

# Home route - renders dashboard
@app.route("/")
def index():
    return render_template("index.html", title="Live Weather Dashboard", location="Dubai")

# API route - returns random weather data
@app.route("/api/weather")
def get_weather():
    data = {
        "temperature": round(random.uniform(20, 45), 1),  # Celsius
        "humidity": random.randint(30, 90),  # Percentage
        "status": random.choice(["Sunny", "Cloudy", "Rainy", "Windy", "Stormy"])
    }
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=False)
