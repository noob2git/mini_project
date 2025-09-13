import matplotlib.pyplot as plt

def plot_rssi(records):
    if not records:
        print("No records to plot")
        return
    ssids = [r["SSID"] for r in records]
    rssi = [r["RSSI"] for r in records]

    plt.bar(ssids, rssi, color="skyblue")
    plt.ylabel("Signal Strength (RSSI %)")
    plt.xlabel("SSID")
    plt.title("Wi-Fi RSSI per SSID")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
