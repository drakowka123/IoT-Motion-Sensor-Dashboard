import random
import time
import json
import paho.mqtt.publish as publish

while True:
    motion_detected = random.choice([0, 0, 0, 1])  # движение бывает не всегда

    data = {
        "motion": motion_detected
    }

    publish.single(
        topic="iot/student/motion",
        payload=json.dumps(data),
        hostname="broker.hivemq.com",
        port=1883
    )

    if motion_detected == 1:
        print("OMG,motion!")
    else:
        print("Unfortunately no motion")

    time.sleep(5)
