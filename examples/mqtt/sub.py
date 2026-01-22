# subscriber.py
import paho.mqtt.client as mqtt
import time
from openai import OpenAI

oa_client = OpenAI(base_url = "https://litellm.oit.duke.edu")

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Successfully connected to broker")
        # Subscribe to topic
        client.subscribe("pythontest/sensors/mysensor")
    else:
        print(f"Connection failed with code {rc}")

def on_message(client, userdata, msg):
    print(f"Received message on topic {msg.topic}: {msg.payload.decode()}")
    payload_text = msg.payload.decode()
    prompt = f"Generate an analysis of this sensor data: \n{payload_text}"
    response_text = call_openai(prompt)
    print("LLM response: ")
    print(response_text)
    
def call_openai(prompt: str) -> str:
    response = oa_client.responses.create(model = "GPT 4.1 Mini", input = prompt)
    text = response.output_text
    return text


# Create subscriber client
subscriber = mqtt.Client()
subscriber.on_connect = on_connect
subscriber.on_message = on_message

# Connect to public broker
print("Connecting to broker...")
subscriber.connect("test.mosquitto.org", 1883, 60)

# Start the subscriber loop
subscriber.loop_start()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("Stopping subscriber...")
    subscriber.loop_stop()
    subscriber.disconnect()
