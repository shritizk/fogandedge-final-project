from sensors.base_sensor import BaseSensor
import random


class TemperatureSensor(BaseSensor):

    def __init__(
        self,
        sensor_id="temp_1"
    ):

        super().__init__(

            sensor_id,

            "temperature",

            initial_value=random.uniform(
                20,
                25
            ),

            min_value=15,

            max_value=45,

            max_change=2

        )