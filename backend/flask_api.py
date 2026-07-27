from flask import Flask, request, jsonify
from datetime import datetime, timezone

app = Flask(__name__)

# Temporary in-memory storage
# This removes AWS/DynamoDB completely for now.
sensor_data = []


@app.route("/sensor-data", methods=["POST"])
def receive_sensor_data():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "status": "error",
            "message": "No JSON data received"
        }), 400

    required_fields = [
        "sensor_id",
        "type",
        "value"
    ]

    for field in required_fields:

        if field not in data:

            return jsonify({
                "status": "error",
                "message": f"Missing required field: {field}"
            }), 400

    # Add timestamp
    data["timestamp"] = datetime.now(
        timezone.utc
    ).isoformat()

    # Store data in memory
    sensor_data.append(data)

    print("\nSensor data received:")
    print(data)

    return jsonify({
        "status": "success",
        "message": "Sensor data received successfully",
        "data": data
    }), 200


@app.route("/sensor-data", methods=["GET"])
def get_sensor_data():

    return jsonify(sensor_data), 200


@app.route("/health", methods=["GET"])
def health_check():

    return jsonify({
        "status": "healthy"
    }), 200


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True,
        threaded=True
    )