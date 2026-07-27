from sensors.base_sensor import BaseSensor
import random


class HumiditySensor(BaseSensor):

    def __init__(
        self,
        sensor_id="humidity_1"
    ):

        super().__init__(

            sensor_id,

            "humidity",

            initial_value=random.uniform(
                40,
                60
            ),

            min_value=30,

            max_value=90,

            max_change=5

        )