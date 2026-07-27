from flask import Flask, render_template, jsonify
import requests
import time


# ============================================================
# FLASK APPLICATION
# ============================================================

app = Flask(__name__)


# ============================================================
# BACKEND CONFIGURATION
# ============================================================

BACKEND_URL = (
    "http://127.0.0.1:5000/sensor-data"
)


# ============================================================
# DASHBOARD PAGE
# ============================================================

@app.route("/")
def dashboard():

    return render_template(
        "index.html"
    )


# ============================================================
# SENSOR DATA API
#
# The browser calls this endpoint.
# This dashboard server then requests the latest data
# from the backend Flask API.
# ============================================================

@app.route(
    "/api/sensor-data"
)
def sensor_data():

    try:

        # ----------------------------------------------------
        # Add timestamp parameter to prevent caching
        # ----------------------------------------------------

        response = requests.get(

            BACKEND_URL,

            params={
                "_": time.time()
            },

            headers={
                "Cache-Control":
                    "no-cache"
            },

            timeout=5

        )


        # ----------------------------------------------------
        # Raise an exception for HTTP errors
        # ----------------------------------------------------

        response.raise_for_status()


        print(
            "Backend response:",
            response.text
        )


        # ----------------------------------------------------
        # Return backend data to browser
        # ----------------------------------------------------

        return (

            response.text,

            200,

            {

                "Content-Type":
                    "application/json",

                "Cache-Control":
                    "no-store, no-cache, "
                    "must-revalidate, max-age=0",

                "Pragma":
                    "no-cache",

                "Expires":
                    "0"

            }

        )


    except Exception as e:

        print(
            "Dashboard backend error:",
            e
        )


        return jsonify({

            "status":
                "error",

            "message":
                "Failed to retrieve sensor data",

            "error":
                str(e)

        }), 500


# ============================================================
# START DASHBOARD
# ============================================================

if __name__ == "__main__":

    app.run(

        host="0.0.0.0",

        port=8000,

        debug=True,

        threaded=True

    )