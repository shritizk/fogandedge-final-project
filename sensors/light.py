from sensors.base_sensor import BaseSensor
import random


class LightSensor(BaseSensor):

    def __init__(
        self,
        sensor_id="light_1"
    ):

        super().__init__(

            sensor_id,

            "light",

            initial_value=random.uniform(
                300,
                700
            ),

            min_value=0,

            max_value=1000,

            max_change=100

        )