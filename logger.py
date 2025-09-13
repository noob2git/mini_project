"""
logger.py
Core logic for log collection
"""

import subprocess
import time
from datetime import datetime
from pathlib import Path
import user_parameters as up


def create_log_folder(base=up.LOG_BASE):
    """Create a folder logs/log_YYYYMMDD_HHMMSS"""
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    folder = Path(base) / f"log_{ts}"
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def run_command(cmd, outfile):
    """Run a shell command and save stdout/stderr to a file"""
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        with open(outfile, "w") as f:
            f.write(result.stdout)
    except Exception as e:
        with open(outfile, "w") as f:
            f.write(f"Error running {cmd}: {e}\n")


def collect_nmcli(folder, ts):
    """Capture nmcli Wi-Fi scan results"""
    run_command(
        ["nmcli", "-f", "SSID,BSSID,SIGNAL,FREQ", "dev", "wifi"],
        folder / f"nmcli_{ts}.txt"
    )


def collect_iw(folder, ts):
    """Capture iw scan results"""
    run_command(
        ["sudo", "iw", "dev", up.WIFI_INTERFACE, "scan"],
        folder / f"iw_{ts}.txt"
    )


def collect_tshark(folder, ts):
    """Capture tshark packet logs (pcap)"""
    run_command(
        ["sudo", "tshark", "-i", up.WIFI_INTERFACE, "-a", f"duration:{up.INTERVAL}"],
        folder / f"tshark_{ts}.pcap"
    )


def collect_logs(folder):
    """Run all enabled log collectors once"""
    ts = datetime.now().strftime("%H%M%S")

    if up.ENABLE_NMCLI:
        collect_nmcli(folder, ts)
    if up.ENABLE_IW:
        collect_iw(folder, ts)
    if up.ENABLE_TSHARK:
        collect_tshark(folder, ts)


def run_session():
    """Run a full logging session with duration & interval"""
    folder = create_log_folder()
    print(f"[INFO] Logging to {folder}")

    start = time.time()
    while time.time() - start < up.DURATION:
        collect_logs(folder)
        time.sleep(up.INTERVAL)

    print("[INFO] Logging session finished")
    return folder
