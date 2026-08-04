# FogEdge: A Scalable Real-Time Sensor Monitoring Platform

FogEdge is a sensor monitoring platform designed to demonstrate the concepts of **Edge Computing, Fog Computing, and Cloud Computing** using simulated IoT sensors.

The system generates sensor data from multiple virtual sensors, processes the data through a Fog layer, detects abnormal conditions, stores the processed information in Amazon DynamoDB, and displays the results through a web-based dashboard.

The project is designed as a modular architecture so that individual components can be improved or scaled independently.

---

## 1. Project Architecture

The main data flow of the system is:

**Sensors → Fog Node → Flask Backend API → Amazon DynamoDB → Dashboard**

### Sensor Layer

The Sensor Layer generates simulated data for different types of IoT sensors:

* Temperature
* Humidity
* Light
* Motion
* Air Quality

Each sensor has a unique sensor identifier and generates values within a suitable range.

The sensors are started by `run.py`. Python threads are used so that multiple sensors can generate data independently.

---

### Fog Layer

The Fog Layer processes sensor data before it is stored in the cloud.

The Fog Node is responsible for:

* Receiving sensor data
* Cleaning and validating data
* Aggregating sensor values
* Detecting abnormal values
* Generating alerts
* Forwarding processed data to the backend

The Fog layer demonstrates the main idea of Fog Computing by performing processing closer to where sensor data is generated.

---

### Backend API

The Flask backend provides the main API for communication between the Fog layer, DynamoDB, and the dashboard.

The backend is responsible for:

* Receiving processed sensor data
* Validating incoming requests
* Adding timestamps
* Storing sensor data in DynamoDB
* Retrieving sensor data for the dashboard

The backend runs on:

`http://localhost:5000`

The main API endpoint is:

`/sensor-data`

A POST request is used to send sensor data to the backend.

A GET request is used to retrieve sensor data from DynamoDB.

---

### Amazon DynamoDB

Amazon DynamoDB is used as the cloud database for the project.

Sensor records contain information such as:

* Sensor ID
* Sensor type
* Sensor value
* Timestamp
* Alert status
* Alert message

The database allows the system to store sensor readings and retrieve them through the Flask backend.

AWS credentials are not stored directly inside the project. The application uses the AWS credentials available through the AWS Cloud9 or EC2 environment.

---

### Dashboard

The project includes a web-based dashboard that displays sensor information.

The dashboard shows:

* Sensor ID
* Sensor type
* Current value
* Alert status
* Timestamp

The dashboard runs on:

`http://localhost:8000`

The dashboard does not directly access DynamoDB. Instead, it requests data from the Flask backend through the dashboard's API proxy.

The data flow is:

**Dashboard → Dashboard Flask App → Backend API → DynamoDB**

The dashboard periodically requests updated data from the backend.

The current implementation provides **near-real-time monitoring using HTTP polling** rather than a true continuous streaming connection.

---

# 2. Project Structure

```text
edge-sense/
│
├── backend/
│   ├── flask_api.py
│   └── sqs_worker.py
│
├── config/
│   └── settings.py
│
├── dashboard/
│   ├── app.py
│   └── templates/
│       └── index.html
│
├── fog/
│   ├── aggregator.py
│   ├── anomaly_detector.py
│   ├── fog_node.py
│   └── processor.py
│
├── sensors/
│   ├── base_sensor.py
│   ├── temperature.py
│   ├── humidity.py
│   ├── light.py
│   ├── motion.py
│   └── air_quality.py
│
├── run.py
├── requirements.txt
└── README.md
```

---

# 3. Main Components

## `run.py`

This is the main entry point for the sensor simulation.

It creates the sensor objects and starts a separate thread for each sensor.

The sensors generate data at regular intervals and send the generated data to the Fog Node.

---

## `sensors/`

This directory contains the virtual IoT sensors.

The `BaseSensor` class provides common functionality for sensors.

The individual sensor classes generate sensor-specific values.

The current sensors are:

* `TemperatureSensor`
* `HumiditySensor`
* `LightSensor`
* `MotionSensor`
* `AirQualitySensor`

---

## `fog/`

This directory contains the Fog Computing components.

### `fog_node.py`

The main Fog processing component.

It receives data from the sensors and passes it through the Fog processing pipeline.

### `processor.py`

Responsible for cleaning and validating sensor data.

### `aggregator.py`

Responsible for calculating aggregated information from sensor values.

### `anomaly_detector.py`

Checks sensor values against predefined thresholds and generates alerts when abnormal conditions are detected.

---

## `backend/flask_api.py`

This is the main backend API.

It receives processed sensor data and stores it in DynamoDB.

It also provides an endpoint for retrieving stored sensor information.

The main API endpoints are:

`POST /sensor-data`

Used to send sensor data to the backend.

`GET /sensor-data`

Used to retrieve sensor data from DynamoDB.

---

## `backend/sqs_worker.py`

This component was developed to support asynchronous processing using Amazon SQS.

The SQS worker receives messages from the queue and attempts to store them in DynamoDB.

The message is deleted from SQS only after successful processing.

The component is useful for demonstrating asynchronous cloud processing and can be reintroduced as part of a larger scalable architecture.

The current simplified architecture focuses on the direct Fog-to-Backend-to-DynamoDB flow.

---

## `dashboard/app.py`

This application runs the web dashboard on port `8000`.

It retrieves sensor data from the backend API running on port `5000`.

The dashboard provides a user-friendly interface for monitoring sensor readings and alerts.

---

# 4. Requirements

The project requires:

* Python 3
* Flask
* Boto3
* Requests
* AWS account
* Amazon DynamoDB
* AWS Cloud9 or another AWS environment with appropriate IAM permissions

Python dependencies can be installed using:

```bash
pip install -r requirements.txt
```

---

# 5. AWS Configuration

The project uses Amazon DynamoDB for cloud storage.

The default AWS region is:

```text
us-east-1
```

The application is designed to use AWS IAM credentials provided by the execution environment.

AWS access keys should **not** be hardcoded into the source code.

When running inside AWS Cloud9 or an EC2 environment, Boto3 can automatically obtain credentials from the available IAM role or AWS credential configuration.

The DynamoDB table used by the project is:

```text
edge-sense-sensor-data
```

The table uses the sensor identifier and timestamp to identify sensor records.

---

# 6. Running the Project

The project requires three main components to run:

1. Sensor and Fog system
2. Flask backend
3. Dashboard

It is recommended to run each component in a separate terminal.

---

## Step 1: Activate the Virtual Environment

From the project directory:

```bash
source venv/bin/activate
```

If the virtual environment does not exist, create one using:

```bash
python3 -m venv venv
```

Then activate it:

```bash
source venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## Step 2: Start the Backend

Run:

```bash
python backend/flask_api.py
```

The backend should run on:

```text
http://localhost:5000
```

The backend API can be tested using:

```bash
curl http://localhost:5000/sensor-data
```

---

## Step 3: Start the Sensor and Fog System

Run:

```bash
python run.py
```

The system will start the virtual sensors.

The sensor data will be passed to the Fog Node for processing.

The terminal should show sensor activity and Fog processing messages.

---

## Step 4: Start the Dashboard

Open another terminal and activate the virtual environment if necessary:

```bash
source venv/bin/activate
```

Run:

```bash
python dashboard/app.py
```

The dashboard will be available at:

```text
http://localhost:8000
```

Open the dashboard in a web browser to view the sensor data.

---

# 7. Testing the Backend

To check whether the backend is running:

```bash
curl http://localhost:5000/sensor-data
```

The backend should return the sensor records stored in DynamoDB.

The dashboard API can be tested using:

```bash
curl http://localhost:8000/api/sensor-data
```

The dashboard API retrieves the information from the backend and returns it to the dashboard.

---

# 8. Data Flow

The complete system works as follows:

1. The virtual sensors generate sensor readings.
2. `run.py` collects the generated readings.
3. The sensor data is sent to the Fog Node.
4. The Fog Node processes and cleans the data.
5. The anomaly detector checks the data for abnormal conditions.
6. Alerts are generated when sensor values exceed predefined thresholds.
7. The processed data is sent to the Flask backend.
8. The Flask backend stores the data in Amazon DynamoDB.
9. The dashboard requests updated information from the backend.
10. The backend retrieves sensor records from DynamoDB.
11. The dashboard displays the sensor information and alerts to the user.

This creates the following overall architecture:

```text
+-----------------------+
|   Virtual Sensors     |
|                       |
| Temperature           |
| Humidity              |
| Light                 |
| Motion                |
| Air Quality           |
+-----------+-----------+
            |
            v
+-----------------------+
|      Fog Node         |
|                       |
| Data Processing       |
| Aggregation           |
| Anomaly Detection     |
+-----------+-----------+
            |
            v
+-----------------------+
|     Flask Backend     |
|       Port 5000       |
+-----------+-----------+
            |
            v
+-----------------------+
|   Amazon DynamoDB     |
|   Cloud Data Storage  |
+-----------+-----------+
            |
            v
+-----------------------+
|      Dashboard        |
|       Port 8000       |
+-----------------------+
```

---

# 9. Alerts and Anomaly Detection

The Fog layer contains an anomaly detection component that checks sensor readings.

When a sensor value exceeds a configured threshold, the system generates an alert.

For example, the system can identify:

* High temperature
* Poor air quality

The alert information is stored with the sensor record and displayed on the dashboard.

This allows abnormal conditions to be identified before the information is presented to the user.

---

# 10. Scalability

The project is designed with scalability in mind.

The system uses separate components for sensors, Fog processing, backend services, cloud storage, and dashboard presentation.

In a larger deployment, multiple Fog Nodes could process data from different groups of sensors.

The Flask backend could also be deployed using multiple instances behind a load balancer.

AWS Auto Scaling could be introduced to automatically increase or decrease backend capacity depending on demand.

Amazon DynamoDB provides managed cloud storage that can support larger workloads as the number of sensors and sensor records increases.

The project can therefore be extended from a small academic prototype into a larger IoT monitoring platform.

---

# 11. Amazon SQS

Amazon SQS was also explored during development as an asynchronous messaging layer.

The SQS architecture was designed to allow sensor data to be placed into a queue before being processed and stored in DynamoDB.

This approach provides benefits such as asynchronous processing and separation between data producers and consumers.

However, testing showed that failed DynamoDB operations could cause messages to remain in the queue and be retried. This created a large message backlog when AWS authentication or database errors occurred.

The project therefore focuses on the simplified direct processing architecture for the current implementation.

A future production implementation could use SQS with:

* Dead-letter queues
* Controlled retry policies
* Visibility timeout configuration
* Queue monitoring
* Error handling
* Automatic scaling of workers

---

# 12. Limitations

The current system has several limitations.

The dashboard uses periodic HTTP polling to retrieve new sensor data. Therefore, it is not a true real-time streaming system.

There may be a short delay between a sensor generating new data and the dashboard displaying it.

The sensors are also simulated rather than connected to physical IoT hardware.

The current implementation does not fully deploy automatic scaling or load balancing.

The system is primarily designed as an academic demonstration of Fog, Edge, and Cloud Computing concepts.

---

# 13. Future Improvements

Possible future improvements include:

* Connecting physical IoT sensors
* Using Raspberry Pi or ESP32 devices
* Introducing AWS IoT Core
* Adding WebSockets for real-time dashboard updates
* Implementing AWS Auto Scaling
* Adding an Application Load Balancer
* Adding authentication and authorisation
* Adding HTTPS communication
* Improving DynamoDB query efficiency
* Adding CloudWatch monitoring
* Reintroducing SQS with proper retry handling
* Adding a dead-letter queue
* Deploying multiple Fog Nodes
* Adding historical sensor graphs
* Adding sensor-specific dashboards
* Adding long-term data analysis

---

# 14. Conclusion

FogEdge demonstrates how Edge, Fog, and Cloud Computing technologies can be combined to create an IoT sensor monitoring platform.

The system generates sensor data, processes the information through a Fog layer, detects abnormal conditions, stores the results in Amazon DynamoDB, and displays the information through a web dashboard.

The modular architecture allows the system to be extended in the future with physical IoT devices, automatic scaling, real-time communication, stronger security, and additional AWS services.

The project provides a practical demonstration of how Fog Computing can reduce the need to send all raw sensor processing directly to the cloud while creating a foundation for a scalable IoT monitoring solution.
