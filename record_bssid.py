from datetime import datetime
import pywifi
import time

wifi = pywifi.PyWiFi()
iface = wifi.interfaces()[0]

iface.scan()
time.sleep(2)
results = iface.scan_results()


for net in results:
    if net.ssid != "":
        print(f"SSID: {net.ssid} | BSSID: {net.bssid} | RSSI: {net.signal}")

ZONE_MAP = {
    "16:f3:ca:47:62:4c:": "Hall",
    "aa:bb:cc:11:22:33": "Bedroom 1",
    "dd:ee:ff:44:55:66": "Kitchen"
}

print("Visitor tracking using BSSID..")

previous_zone = None
entry_time = time.strftime("%H:%M:%S")

file = open("visitor_log_bssid.txt", "w")
file.write("Visitor Session Started\n")
file.write(f"Entry Time: {entry_time}\n\n")
file.write("Time       | Zone\n")
file.write("-------------------------\n")


try:
    while True:
        iface.scan()
        time.sleep(2)
        results = iface.scan_results()

        strongest_net = None

        for net in results:
            if net.bssid:
                if strongest_net is None or net.signal > strongest_net.signal:
                    strongest_net = net
        
        if strongest_net:   
            current_zone = ZONE_MAP.get(strongest_net.bssid, "Unknown Zone")
            timestamp = datetime.now().strftime("%H:%M:%S")
            if current_zone != previous_zone:
                log = f"{timestamp:<10} | {current_zone}\n"
                print(log.strip())
                file.write(log)
                file.flush()
                previous_zone = current_zone
        time.sleep(2)

except KeyboardInterrupt:
    exit_time = time.strftime("%H:%M:%S")
    print("\nVisitor Session Ended")

    file.write(f"\nExit Time: {exit_time}\n")
    file.close()