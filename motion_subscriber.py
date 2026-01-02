import paho.mqtt.client as mqtt
import json
import sqlite3

conn = sqlite3.connect(r"C:\Users\esmag\Desktop\IOT\motion_data.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS motion_sensor (
    time DATETIME DEFAULT CURRENT_TIMESTAMP,
    motion INTEGER
)
""")

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    cursor.execute(
        "INSERT INTO motion_sensor (motion) VALUES (?)",
        (data["motion"],)
    )
    conn.commit()
    print("Saved to DB:", data)

client = mqtt.Client()
client.connect("broker.hivemq.com", 1883)
client.subscribe("iot/student/motion")
client.on_message = on_message

client.loop_forever()
