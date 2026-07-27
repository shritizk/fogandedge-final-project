import random
from datetime import datetime, timezone


class BaseSensor:

    def __init__(
        self,
        sensor_id,
        sensor_type,
        initial_value,
        min_value,
        max_value,
        max_change
    ):

        self.sensor_id = sensor_id

        self.sensor_type = sensor_type

        self.value = initial_value

        self.min_value = min_value

        self.max_value = max_value

        self.max_change = max_change


    def generate_data(self):

        # -------------------------------------------------
        # Generate a small change from the previous value
        # -------------------------------------------------

        change = random.uniform(
            -self.max_change,
            self.max_change
        )


        # -------------------------------------------------
        # Update current sensor value
        # -------------------------------------------------

        self.value += change


        # -------------------------------------------------
        # Keep value inside allowed range
        # -------------------------------------------------

        self.value = max(

            self.min_value,

            min(
                self.value,
                self.max_value
            )

        )


        # -------------------------------------------------
        # Round sensor value
        # -------------------------------------------------

        self.value = round(

            self.value,

            2

        )


        # -------------------------------------------------
        # Return sensor reading
        # -------------------------------------------------

        return {

            "sensor_id":
                self.sensor_id,

            "type":
                self.sensor_type,

            "value":
                self.value,

            "timestamp":
                datetime.now(
                    timezone.utc
                ).isoformat()

        }