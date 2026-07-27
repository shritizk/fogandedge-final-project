import threading
import time

from config.settings import (
    NUMBER_OF_SENSORS,
    SENSOR_INTERVAL_SECONDS
)

from sensors.temperature import TemperatureSensor
from sensors.humidity import HumiditySensor
from sensors.light import LightSensor
from sensors.motion import MotionSensor
from sensors.air_quality import AirQualitySensor

from fog.fog_node import FogNode

from iot_client import (
    connect,
    disconnect,
    publish_sensor_data,
    set_fog_node
)


# ============================================================
# CREATE FOG NODE
# ============================================================

fog = FogNode()


# ============================================================
# REGISTER FOG NODE WITH AWS IOT CLIENT
# ============================================================

set_fog_node(
    fog
)


# ============================================================
# SENSOR LOOP
# ============================================================

def sensor_loop(
    sensor
):

    while True:

        try:

            # ------------------------------------------------
            # Generate sensor data
            # ------------------------------------------------

            data = (

                sensor

                .generate_data()

            )


            # ------------------------------------------------
            # Publish sensor data to AWS IoT
            #
            # AWS IoT will deliver this message back to
            # the Fog Node through the MQTT subscription.
            # ------------------------------------------------

            publish_sensor_data(

                data

            )


            # ------------------------------------------------
            # Wait before next reading
            # ------------------------------------------------

            time.sleep(

                SENSOR_INTERVAL_SECONDS

            )


        except Exception as e:

            print(

                f"Sensor error "

                f"({sensor.sensor_id}):",

                e

            )


            time.sleep(

                5

            )


# ============================================================
# CREATE SENSOR ID
# ============================================================

def create_sensor_id(

    prefix,

    number

):

    return (

        f"{prefix}_{number}"

    )


# ============================================================
# CREATE ALL SENSORS
# ============================================================

def create_sensors():

    sensors = []


    # --------------------------------------------------------
    # Temperature sensors
    # --------------------------------------------------------

    for i in range(

        1,

        NUMBER_OF_SENSORS + 1

    ):

        sensors.append(

            TemperatureSensor(

                create_sensor_id(

                    "temp",

                    i

                )

            )

        )


    # --------------------------------------------------------
    # Humidity sensors
    # --------------------------------------------------------

    for i in range(

        1,

        NUMBER_OF_SENSORS + 1

    ):

        sensors.append(

            HumiditySensor(

                create_sensor_id(

                    "humidity",

                    i

                )

            )

        )


    # --------------------------------------------------------
    # Light sensors
    # --------------------------------------------------------

    for i in range(

        1,

        NUMBER_OF_SENSORS + 1

    ):

        sensors.append(

            LightSensor(

                create_sensor_id(

                    "light",

                    i

                )

            )

        )


    # --------------------------------------------------------
    # Motion sensors
    # --------------------------------------------------------

    for i in range(

        1,

        NUMBER_OF_SENSORS + 1

    ):

        sensors.append(

            MotionSensor(

                create_sensor_id(

                    "motion",

                    i

                )

            )

        )


    # --------------------------------------------------------
    # Air quality sensors
    # --------------------------------------------------------

    for i in range(

        1,

        NUMBER_OF_SENSORS + 1

    ):

        sensors.append(

            AirQualitySensor(

                create_sensor_id(

                    "air",

                    i

                )

            )

        )


    return sensors


# ============================================================
# CREATE SENSORS
# ============================================================

sensors = create_sensors()


# ============================================================
# DISPLAY CONFIGURATION
# ============================================================

print()

print(
    "========================================"
)

print(
    "     EdgeSense IoT Sensor System"
)

print(
    "========================================"
)

print(
    f"Sensors per type: "
    f"{NUMBER_OF_SENSORS}"
)

print(
    f"Total sensors: "
    f"{len(sensors)}"
)

print(
    f"Sensor interval: "
    f"{SENSOR_INTERVAL_SECONDS} seconds"
)

print(
    "AWS IoT Topic:"
)

print(
    "edge-sense/sensors/data"
)

print(
    "========================================"
)

print()


# ============================================================
# CONNECT TO AWS IOT
# ============================================================

try:

    connect()


except Exception as e:

    print()

    print(
        "========================================"
    )

    print(
        "AWS IoT connection failed."
    )

    print(
        "========================================"
    )

    print(
        "Error:",
        e
    )

    print()

    raise


# ============================================================
# START SENSOR THREADS
# ============================================================

threads = []


for sensor in sensors:

    thread = threading.Thread(

        target=sensor_loop,

        args=(

            sensor,

        ),

        daemon=True

    )


    thread.start()


    threads.append(

        thread

    )


# ============================================================
# KEEP APPLICATION RUNNING
# ============================================================

try:

    while True:

        time.sleep(

            1

        )


except KeyboardInterrupt:

    print()

    print(
        "Stopping EdgeSense..."
    )


    disconnect()