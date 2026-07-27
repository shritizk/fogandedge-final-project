class AnomalyDetector:


    def check(self, data):

        sensor_type = data["type"]
        value = data["value"]


        if sensor_type == "temperature":

            if value > 40:

                return {
                    "alert": True,
                    "message": "High temperature detected"
                }



        elif sensor_type == "humidity":

            if value > 90:

                return {
                    "alert": True,
                    "message": "High humidity detected"
                }



        elif sensor_type == "air_quality":

            if value > 400:

                return {
                    "alert": True,
                    "message": "Poor air quality detected"
                }



        return {
            "alert": False,
            "message": "Normal"
        }