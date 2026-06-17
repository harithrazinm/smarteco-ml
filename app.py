from flask import Flask
from flask import request
from flask import jsonify

import joblib

app = Flask(__name__)

model = joblib.load(
    "temperature_model.pkl"
)

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    temperature = float(
        data["temperature"]
    )

    humidity = float(
        data["humidity"]
    )

    hour = int(
        data["hour"]
    )

    minute = int(
        data["minute"]
    )

    prediction = model.predict(
        [[
            temperature,
            humidity,
            hour,
            minute
        ]]
    )

    return jsonify({
        "predicted_temperature":
        round(
            float(prediction[0]),
            2
        )
    })

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )