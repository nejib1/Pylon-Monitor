# Pylontech in Home Assistant

Two ways, both built into the device. Pick one: running both gives you every value twice.

| | MQTT (recommended) | REST |
|---|---|---|
| You need | the Mosquitto broker add-on | nothing |
| You do | fill in 4 fields on the device | paste a YAML block |
| You get | 11 sensors, plus 5 per battery | 6 sensors, plus health and cycles per battery |
| Refresh | after each battery reading (60 s by default, 30 to 300 s) | every 30 s |
| Device offline | sensors turn "unavailable" | last request fails |

No HACS, no custom integration.

## MQTT

1. In Home Assistant, create a user for the device (*Settings › People*, with "Allow login"). Do not reuse your own login.
2. On the device, open *Settings*, card *Home Assistant — MQTT*: broker IP, port 1883, that user and its password. *Save changes*.
3. A device called **Pylon-Monitor** appears under *Settings › Devices & services › MQTT*.

| Sensor | Entity | Unit |
|---|---|---|
| Battery SOC | `sensor.pylon_monitor_battery_soc` | % |
| Battery SOH | `sensor.pylon_monitor_battery_soh` | % |
| Battery voltage | `sensor.pylon_monitor_battery_voltage` | V |
| Battery current | `sensor.pylon_monitor_battery_current` | A |
| Battery power | `sensor.pylon_monitor_battery_power` | W |
| Battery temp | `sensor.pylon_monitor_battery_temp` | °C |
| MOSFET temp | `sensor.pylon_monitor_mosfet_temp` | °C |
| Charge cycles | `sensor.pylon_monitor_charge_cycles` | |
| Battery state | `sensor.pylon_monitor_battery_state` | |
| Cell imbalance | `sensor.pylon_monitor_cell_imbalance` | mV |
| Battery count | `sensor.pylon_monitor_battery_count` | |

Power and current are **positive when charging, negative when discharging**.

With two batteries or more, each one also gets its SOC, SOH, cycles, voltage and state, for example `sensor.pylon_monitor_battery_1_soc`. Model and serial number are in the attributes.

Renamed your device? The entity names follow its name. The topics are in [mqtt.md](mqtt.md).

## REST

On the device, *Settings › Home Assistant — REST* shows a block with your address, your access key and one pair of sensors per battery. Copy it into `configuration.yaml` and restart Home Assistant.

A generic version is in [home-assistant-rest-sensor.yaml](../examples/home-assistant-rest-sensor.yaml).

## Then what?

- [A dashboard card](../examples/home-assistant-dashboard-card.yaml): gauge, power, health, 24-hour graph.
- [Four automations](../examples/home-assistant-automations.yaml): battery low, cells drifting apart, device offline, water heater on surplus.
- [The Energy dashboard](../examples/home-assistant-energy-dashboard.yaml): kWh in and out.

## If something is wrong

| You see | Look at |
|---|---|
| No device under MQTT | On the device's dashboard, the *Home Assistant (MQTT)* line must say *Connected*. If not: broker IP, user, password |
| Sensors "unavailable" | The device lost its power, its WiFi or the broker. It retries by itself |
| REST sensors empty after an update | The access key is missing: add `?key=ACCESS-KEY` to the address |
| Every value twice | MQTT and REST are both on. Remove one |
| Only one battery | The cable between the batteries must leave LINK PORT 1 of the master and enter LINK PORT 0 of the next |

Step by step with pictures, in 6 languages: [pylon-monitor.com/home-assistant](https://pylon-monitor.com/home-assistant).
