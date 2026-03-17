import pywifi
import time
from datetime import datetime

wifi = pywifi.PyWiFi()
iface = wifi.interfaces()[0]

ZONE_MAP = {
    "SKM M21": "Hall",
    "narzo 50i": "Bedroom 1",
    "Zone 3": "Bedroom 2",
    "Zone 4": "Kitchen"
}

print("Visitor Tracking Started... Press CTRL+C to stop\n")

previous_zone = None
entry_time = datetime.now().strftime("%H:%M:%S")

# Open file in write mode
with open("visitor_log.txt", "w") as file:
    file.write("Visitor Session Started\n")
    file.write(f"Entry Time: {entry_time}\n\n")

try:
    while True:
        iface.scan()
        time.sleep(2)
        results = iface.scan_results()

        strongest_net = None

        for net in results:
            if net.ssid != "":
                if strongest_net is None or net.signal > strongest_net.signal:
                    strongest_net = net

        if strongest_net:
            current_zone = ZONE_MAP.get(strongest_net.ssid, "Unknown Zone")
            timestamp = datetime.now().strftime("%H:%M:%S")

            if current_zone != previous_zone:
                log = f"{timestamp} - {current_zone}\n"
                print(log.strip())

                with open("visitor_log.txt", "a") as file:
                    file.write(log)

                previous_zone = current_zone

        time.sleep(2)

except KeyboardInterrupt:
    exit_time = datetime.now().strftime("%H:%M:%S")
    print("\nVisitor Session Ended")

    with open("visitor_log.txt", "a") as file:
        file.write(f"\nExit Time: {exit_time}\n")
