import json
import os
import threading

from awscrt import mqtt
from awsiot import mqtt_connection_builder


# ============================================================
# AWS IOT CONFIGURATION
# ============================================================

AWS_IOT_ENDPOINT = (
    "a35xhmjx26oqvh-ats.iot.us-east-1.amazonaws.com"
)

AWS_IOT_TOPIC = (
    "edge-sense/sensors/data"
)


# ============================================================
# CERTIFICATE PATHS
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

CERT_DIR = os.path.join(
    BASE_DIR,
    "certs"
)

CERTIFICATE_PATH = os.path.join(
    CERT_DIR,
    "edge-sense-simulator.cert.pem"
)

PRIVATE_KEY_PATH = os.path.join(
    CERT_DIR,
    "edge-sense-simulator.private.key"
)

ROOT_CA_PATH = os.path.join(
    CERT_DIR,
    "root-CA.crt"
)


# ============================================================
# MQTT CONNECTION
# ============================================================

mqtt_connection = None

connected_event = threading.Event()

fog_node = None


# ============================================================
# SET FOG NODE
# ============================================================

def set_fog_node(node):

    global fog_node

    fog_node = node


# ============================================================
# CONNECTION INTERRUPTED
# ============================================================

def on_connection_interrupted(
    connection,
    error,
    **kwargs
):

    print(
        "AWS IoT connection interrupted:",
        error
    )


# ============================================================
# CONNECTION RESUMED
# ============================================================

def on_connection_resumed(
    connection,
    return_code,
    session_present,
    **kwargs
):

    print(
        "AWS IoT connection resumed"
    )

    print(
        "Return code:",
        return_code
    )

    print(
        "Session present:",
        session_present
    )


# ============================================================
# RECEIVE MESSAGE
# ============================================================

def on_message_received(
    topic,
    payload,
    **kwargs
):

    try:

        if isinstance(
            payload,
            bytes
        ):

            payload = payload.decode(
                "utf-8"
            )


        data = json.loads(
            payload
        )


        print()

        print(
            "AWS IoT → Fog:"
        )

        print(
            data
        )


        # ----------------------------------------------------
        # Send data to Fog Node
        # ----------------------------------------------------

        if fog_node is not None:

            fog_node.receive_data(
                data
            )

        else:

            print(
                "WARNING: Fog Node is not connected."
            )


    except Exception as e:

        print(
            "Error processing IoT message:",
            e
        )


# ============================================================
# CONNECT TO AWS IOT
# ============================================================

def connect():

    global mqtt_connection


    print()

    print(
        "Connecting to AWS IoT Core..."
    )


    mqtt_connection = (

        mqtt_connection_builder

        .mtls_from_path(

            endpoint=AWS_IOT_ENDPOINT,

            cert_filepath=CERTIFICATE_PATH,

            pri_key_filepath=PRIVATE_KEY_PATH,

            ca_filepath=ROOT_CA_PATH,

            client_id="basicPubSub",
            

            clean_session=False ,

            keep_alive_secs=30,

            on_connection_interrupted=
                on_connection_interrupted,

            on_connection_resumed=
                on_connection_resumed

        )

    )


    # --------------------------------------------------------
    # Connect
    # --------------------------------------------------------

    connect_future = (

        mqtt_connection

        .connect()

    )


    connect_future.result()


    connected_event.set()


    print()

    print(
        "Connected to AWS IoT Core."
    )


    # ========================================================
    # SUBSCRIBE
    # ========================================================

    print()

    print(
        "Subscribing to:",
        AWS_IOT_TOPIC
    )


    subscribe_future, packet_id = (

        mqtt_connection

        .subscribe(

            topic=AWS_IOT_TOPIC,

            qos=mqtt.QoS.AT_LEAST_ONCE,

            callback=on_message_received

        )

    )


    subscribe_future.result()


    print()

    print(
        "Successfully subscribed to AWS IoT."
    )


    print(
        "Waiting for sensor data..."
    )


# ============================================================
# PUBLISH SENSOR DATA
# ============================================================

def publish_sensor_data(
    data
):

    if mqtt_connection is None:

        print(
            "AWS IoT connection is not available."
        )

        return


    if not connected_event.is_set():

        print(
            "AWS IoT is not connected."
        )

        return


    try:

        payload = json.dumps(
            data
        )


        mqtt_connection.publish(

            topic=AWS_IOT_TOPIC,

            payload=payload,

            qos=mqtt.QoS.AT_LEAST_ONCE

        )


        print()

        print(
            "Sensor → AWS IoT:"
        )

        print(
            data
        )


    except Exception as e:

        print(
            "AWS IoT publish error:",
            e
        )


# ============================================================
# DISCONNECT
# ============================================================

def disconnect():

    global mqtt_connection


    if mqtt_connection is None:

        return


    if not connected_event.is_set():

        return


    try:

        print()

        print(
            "Disconnecting from AWS IoT..."
        )


        disconnect_future = (

            mqtt_connection

            .disconnect()

        )


        disconnect_future.result()


        connected_event.clear()


        print(
            "Disconnected from AWS IoT."
        )


    except Exception as e:

        print(
            "Disconnect error:",
            e
        )