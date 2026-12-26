# JSON API

```
GET http://pylon-monitor.local/api.json?key=ACCESS-KEY
```

- **Address**: `pylon-monitor.local`, or the IP address shown on the screen and in your router.
- **Key**: on the device, *Settings › Access key*. Without it the device refuses the request.
- **Pace**: one request every 30 to 60 seconds is plenty. The battery itself is read every 60 seconds by default.
- **Read only**: nothing can be changed through this address.

Full example: [api-response-example.json](../examples/api-response-example.json).

## Fields

| Field | Meaning |
|---|---|
| `battery_link` | `true` when the battery answers |
| `summary.soc` | Charge, % |
| `summary.voltage` | V |
| `summary.current` | A, positive when charging |
| `summary.power` | W, positive when charging |
| `summary.state` | `Charging`, `Discharging`, `Idle`… |
| `summary.units` | Number of batteries |
| `health.soh` | State of health, % |
| `health.cycles` | Charge cycles |
| `temps.battery`, `temps.mosfet` | °C |
| `temps.low`, `temps.high` | Coldest and warmest cell, °C |
| `cells.count` | Number of cells |
| `cells.min`, `cells.max`, `cells.delta` | Lowest cell, highest cell and the gap, mV |
| `unitsDetail[]` | The same figures for each battery, with two batteries or more |
| `net.rssi` | WiFi signal, dBm |

Good to know:

- `soh` is under `health`, not under `summary`.
- `unitsDetail[0]` is Battery 1.
- High-voltage packs report neither health nor cycles: both stay at `0`. Treat that as "unknown".
- New fields can appear with an update. Ignore the ones you do not know.

## Try it

```bash
curl -s "http://pylon-monitor.local/api.json?key=ACCESS-KEY" | jq .summary
```

Or with Python: [read_battery.py](../examples/read_battery.py).

## From outside your home

Do not open a port on your router. The free online dashboard can give you a private HTTPS link to the same data: *Settings › Cloud dashboard* on the device. Anyone who has that link can read the figures, so share it with care. Untick the box and it stops.
