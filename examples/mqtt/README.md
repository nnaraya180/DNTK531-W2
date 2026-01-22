# MQTT

# Project Description
This project integrates an MQTT subscriber with a large language model (LLM) to process incoming sensor data in real time.

## Install

```
pip install paho-mqtt
```

## Run Publisher

```
python pub.py
```

## Run Subscriber

```
python sub.py
```

## Run llm_test

```
python llm_test.py
```

# Example Usage
A practical example of this system is a smart thermostat that publishes temperature and humidity readings over MQTT. The subscriber receives this data and forwards it to a LLM, which analyzes the data and recommends adjustments to the system. These recommendations can then be used by a control system to update thermostat settings, forming a closed feedback loop between sensing, analysis, and actuation.

# AI disclore
Used AI to help learn syntax and help form my README into full sentences. 