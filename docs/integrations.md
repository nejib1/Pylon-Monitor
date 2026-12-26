# Other systems

Everything goes through one of two doors: the [JSON address](json-api.md) or [MQTT](mqtt.md). If your system speaks MQTT, prefer it: values arrive by themselves and you know when the device is offline.

## Node-RED

Import [node-red-flow.json](../examples/node-red-flow.json) (*menu › Import*), then put your address and access key in the *read the battery* node.

With MQTT: an *mqtt in* node on `pylon-monitor/state`, output "a parsed JSON object".

## openHAB

Install the HTTP binding and the JSONPath transformation, then copy the two files from [examples/openhab](../examples/openhab) into `things` and `items`.

## Jeedom

Install the JSON plugin from the market and point an equipment at `http://DEVICE-IP/api.json?key=ACCESS-KEY`. Then add the commands:

| Command | Path | Unit |
|---|---|---|
| Charge | `summary>soc` | % |
| Power | `summary>power` | W |
| Voltage | `summary>voltage` | V |
| Current | `summary>current` | A |
| State | `summary>state` | |
| Health | `health>soh` | % |
| Cell imbalance | `cells>delta` | mV |

## Domoticz

Create virtual sensors, then let a small script fill them every minute. [read_battery.py](../examples/read_battery.py) shows how to read the battery; send the values on with Domoticz's own API (`type=command&param=udevice`).

## ioBroker

Point the MQTT adapter at the same broker as the device and subscribe to `pylon-monitor/#`.

## Grafana, Telegraf, EVCC, your own scripts

Anything that can read a JSON address or subscribe to a topic will do. For long histories, let Telegraf or Home Assistant store the values and Grafana draw them.

## Tuya, SmartLife

They only talk to their own cloud, so the local address is no use to them. [What is possible](https://pylon-monitor.com/customer-questions/smartlife-tuya-integration).
