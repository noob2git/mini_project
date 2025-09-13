def parse_log(path):
    """Parse nmcli log file and return list of dicts."""
    records = []
    with open(path) as f:
        lines = f.readlines()[1:]  # skip header
        for line in lines:
            parts = line.strip().split()
            if len(parts) >= 4:
                ssid = parts[0]
                bssid = parts[1]
                signal = int(parts[2])   # RSSI in %
                freq = parts[3]
                records.append({"SSID": ssid, "BSSID": bssid,
                                "RSSI": signal, "Freq": freq})
    return records
