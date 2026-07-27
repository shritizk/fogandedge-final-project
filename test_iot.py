import time

from iot_client import (
    connect,
    publish_sensor_data,
    disconnect
)


connected = False


try:

    # --------------------------------------------------------
    # Connect to AWS IoT
    # --------------------------------------------------------

    connect()

    connected = True


    # --------------------------------------------------------
    # Test message
    # --------------------------------------------------------

    data = {

        "sensor_id":
            "test_sensor_1",

        "type":
            "temperature",

        "value":
            25,

        "timestamp":
            time.time()

    }


    # --------------------------------------------------------
    # Publish test data
    # --------------------------------------------------------

    publish_sensor_data(

        data

    )


    # --------------------------------------------------------
    # Keep connection alive
    # --------------------------------------------------------

    time.sleep(

        5

    )


except Exception as e:

    print()

    print(
        "========================================"
    )

    print(
        "AWS IoT TEST FAILED"
    )

    print(
        "========================================"
    )

    print(

        "Error:",

        repr(e)

    )

    print()

    print(

        "The connection was not established."

    )


finally:

    if connected:

        try:

            disconnect()

        except Exception as e:

            print(

                "Disconnect error:",

                e

            )