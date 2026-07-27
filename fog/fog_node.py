import requests

from fog.processor import Processor
from fog.aggregator import Aggregator
from fog.anomaly_detector import AnomalyDetector


class FogNode:

    def __init__(self):

        self.processor = Processor()
        self.aggregator = Aggregator()
        self.detector = AnomalyDetector()

    def receive_data(self, data):

        print("\nFog received:")
        print(data)

        # Clean data
        data = self.processor.clean_data(data)

        if data is None:
            return

        # Aggregate data by sensor type
        self.aggregator.add(
            data["type"],
            data["value"]
        )

        avg = self.aggregator.average(
            data["type"]
        )

        print(f"Average {data['type']}: {avg}")

        # Detect anomalies
        alert = self.detector.check(data)

        if alert["alert"]:
            print(f"⚠️ ALERT: {alert['message']}")

        # Add alert information before sending
        data["alert"] = alert["alert"]
        data["message"] = alert["message"]

        # Send processed data to backend
        self.send_to_backend(data)

    def send_to_backend(self, data):

        try:

            response = requests.post(
                "http://localhost:5000/sensor-data",
                json=data,
                timeout=3
            )

            print(f"Sent to backend: {response.status_code}")

        except Exception as e:

            print(f"Backend unavailable: {e}")