import time
import json

import paho.mqtt.client as mqtt
from pymodbus.client import ModbusTcpClient


MODBUS_HOST = "modbus-simulator"
MODBUS_PORT = 5020

MQTT_BROKER = "mqtt"
MQTT_PORT = 1883
MQTT_TOPIC = "building/ahu1/modbus"


mqtt_client = mqtt.Client()
mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)

modbus_client = ModbusTcpClient(MODBUS_HOST, port=MODBUS_PORT)


while True:
    if not modbus_client.connect():
        print("Could not connect to Modbus device")
        time.sleep(5)
        continue

    result = modbus_client.read_holding_registers(
        address=0,
        count=4,
        slave=1
    )

    if result.isError():
        print("Modbus read error")
        time.sleep(5)
        continue

    registers = result.registers

    data = {
        "temperature": registers[0] / 10,
        "humidity": registers[1] / 10,
        "fan_speed_percent": registers[2],
        "filter_alarm": bool(registers[3])
    }

    payload = json.dumps(data)

    mqtt_client.publish(MQTT_TOPIC, payload)

    print(f"Published to MQTT: {payload}")

    time.sleep(5)