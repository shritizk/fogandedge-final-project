import os


# ============================================================
# AWS CONFIGURATION
# ============================================================

AWS_REGION = os.getenv(
    "AWS_REGION",
    "us-east-1"
)


# ============================================================
# SENSOR SIMULATION CONFIGURATION
# ============================================================

# Number of sensors to create for each sensor type.
#
# Example:
#
# 2 = 10 total sensors
# 5 = 25 total sensors
# 10 = 50 total sensors

NUMBER_OF_SENSORS = int(

    os.getenv(

        "NUMBER_OF_SENSORS",

        "5"

    )

)


# ============================================================
# SENSOR DATA GENERATION INTERVAL
# ============================================================

# Number of seconds between sensor readings.

SENSOR_INTERVAL_SECONDS = int(

    os.getenv(

        "SENSOR_INTERVAL_SECONDS",

        "10"

    )

)