class Aggregator:


    def __init__(self):

        self.values = {}


    def add(self, sensor_type, value):

        if sensor_type not in self.values:

            self.values[sensor_type] = []


        self.values[sensor_type].append(value)



    def average(self, sensor_type):

        if sensor_type not in self.values:

            return 0


        values = self.values[sensor_type]


        return round(
            sum(values) / len(values),
            2
        )