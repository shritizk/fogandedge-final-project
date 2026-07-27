from sensors.base_sensor import BaseSensor
import random


class AirQualitySensor(BaseSensor):

    def __init__(
        self,
        sensor_id="air_1"
    ):

        super().__init__(

            sensor_id,

            "air_quality",

            initial_value=random.uniform(
                100,
                250
            ),

            min_value=0,

            max_value=500,

            max_change=50

        )