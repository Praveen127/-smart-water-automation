import json
import time
import random
import paho.mqtt.client as mqtt
from utils.config import Config

class DeviceSimulator:
    def __init__(self):
        self.client = mqtt.Client()
        self.client.connect(Config.MQTT_BROKER, Config.MQTT_PORT)

    def send_data(self, device_id, flow=None):
        payload = {
            "device_id": device_id,
            "flow": flow if flow else random.uniform(1.0, 10.0),
            "pressure": random.uniform(20, 100),
            "timestamp": int(time.time())
        }
        self.client.publish("water/sensor", json.dumps(payload))
        time.sleep(1)
