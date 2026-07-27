from sensors.base_sensor import BaseSensor
import random


class MotionSensor(BaseSensor):

    def __init__(
        self,
        sensor_id="motion_1"
    ):

        super().__init__(

            sensor_id,

            "motion",

            initial_value=0,

            min_value=0,

            max_value=1,

            max_change=1

        )


    def generate_data(self):

        # -------------------------------------------------
        # Simulate movement detection
        #
        # 0 = No movement
        # 1 = Movement detected
        # -------------------------------------------------

        movement = random.choice(

            [0, 1]

        )


        self.value = movement


        return {

            "sensor_id":
                self.sensor_id,

            "type":
                self.sensor_type,

            "value":
                self.value

        }