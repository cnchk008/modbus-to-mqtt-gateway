# Modbus to MQTT Gateway

## Purpose

This project demonstrates a simple OT/IT integration pattern.

A simulated Modbus TCP HVAC device is read by a Python gateway. The gateway publishes the data to MQTT, where it can be consumed by Node-RED, Grafana, SCADA or AI analytics tools.

## Architecture

```text
Modbus TCP HVAC Simulator
        ↓
Python Modbus Gateway
        ↓
MQTT Broker
        ↓
Node-RED / Dashboard / AI Analytics