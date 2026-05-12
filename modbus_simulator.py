import random
import time
import threading

from pymodbus.server import StartTcpServer
from pymodbus.datastore import ModbusSequentialDataBlock
from pymodbus.datastore import ModbusSlaveContext, ModbusServerContext


store = ModbusSlaveContext(
    hr=ModbusSequentialDataBlock(0, [0] * 100)
)

context = ModbusServerContext(slaves=store, single=True)


def update_registers():
    while True:
        temperature = int(random.uniform(20.0, 28.0) * 10)
        humidity = int(random.uniform(35.0, 65.0) * 10)
        fan_speed = random.randint(30, 100)
        filter_alarm = random.choice([0, 0, 0, 1])

        values = [
            temperature,
            humidity,
            fan_speed,
            filter_alarm
        ]

        store.setValues(3, 0, values)

        print({
            "temperature": temperature / 10,
            "humidity": humidity / 10,
            "fan_speed_percent": fan_speed,
            "filter_alarm": bool(filter_alarm)
        })

        time.sleep(5)


threading.Thread(target=update_registers, daemon=True).start()

print("Starting Modbus TCP simulator on localhost:5020")
StartTcpServer(context=context, address=("0.0.0.0", 5020))