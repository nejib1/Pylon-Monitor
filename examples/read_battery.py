#!/usr/bin/env python3
"""Read a Pylontech battery through a Pylon-Monitor. Python 3.8+, nothing to install.

    python3 read_battery.py pylon-monitor.local ACCESS-KEY

The access key is on the device: Settings > Access key.
"""
import json
import sys
import urllib.error
import urllib.parse
import urllib.request


def read(host, key):
    url = f"http://{host}/api.json?key={urllib.parse.quote(key)}"
    with urllib.request.urlopen(url, timeout=10) as answer:
        return json.load(answer)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    try:
        data = read(sys.argv[1], sys.argv[2])
    except urllib.error.HTTPError as error:
        sys.exit(f"The device answered {error.code}. Check the access key.")
    except OSError as error:
        sys.exit(f"Cannot reach the device: {error}")

    s, health, cells = data["summary"], data["health"], data["cells"]
    print(f"{s['soc']} %  {s['state']}  {s['power']:.0f} W  {s['voltage']:.2f} V  {s['current']:.2f} A")
    # High-voltage packs report neither health nor cycles: the device sends 0.
    if health["soh"]:
        print(f"Health {health['soh']} %, {health['cycles']} cycles")
    if cells["count"]:
        print(f"{cells['count']} cells, {cells['min']} to {cells['max']} mV (gap {cells['delta']} mV)")
    for number, unit in enumerate(data.get("unitsDetail", []), 1):
        print(f"  Battery {number}: {unit['soc']} %  health {unit.get('soh') or '-'} %  "
              f"{unit['voltage']:.2f} V  {unit.get('model') or ''}")


if __name__ == "__main__":
    main()
