# MQTT topics

Turn MQTT on in the device's *Settings*, card *Home Assistant — MQTT*. It works with any broker, with or without Home Assistant. Empty the *Broker IP* field to turn it off.

`pylon-monitor` below is the device name. If you changed it in *Settings*, use yours.

| Topic | Content |
|---|---|
| `pylon-monitor/state` | The whole pack, JSON, after each reading |
| `pylon-monitor/battery1/state`, `battery2`… | Each battery, JSON, with two batteries or more |
| `pylon-monitor/status` | `online` or `offline`, retained |
| `homeassistant/sensor/pylon-monitor/…/config` | Discovery messages for Home Assistant |

`pylon-monitor/state`:

```json
{
  "soc": 94, "soh": 96, "voltage": 48.62, "current": -7.20, "power": -350.1,
  "temp": 23.4, "mostemp": 28.1, "cycles": 486, "celldelta": 12,
  "units": 2, "state": "Discharging"
}
```

`pylon-monitor/battery1/state`:

```json
{
  "voltage": 48.61, "current": -3.60, "power": -175.0, "soc": 94, "soh": 97,
  "cycles": 480, "state": "Discharging", "model": "US3000C",
  "cell_min_mv": 3238, "cell_max_mv": 3247, "cell_delta_mv": 9, "cell_count": 15
}
```

Watch it live:

```bash
mosquitto_sub -h BROKER-IP -u USER -P PASSWORD -t 'pylon-monitor/#' -v
```

When the device loses its power or its WiFi, the broker publishes `offline` by itself. Check that topic before trusting an old value.
