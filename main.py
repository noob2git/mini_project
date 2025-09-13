from capture import capture_logs
from parser import parse_log
from storage import save_csv, save_json
from plotter import plot_rssi

def main():
    logfile = capture_logs()
    if logfile:
        records = parse_log(logfile)
        if records:
            save_csv(records, "wifi.csv")
            save_json(records, "wifi.json")
            plot_rssi(records)
        else:
            print("No Wi-Fi networks found")
    else:
        print("Log capture failed")

if __name__ == "__main__":
    main()
