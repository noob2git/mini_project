import subprocess
from datetime import datetime
from pathlib import Path

def capture_logs(outdir="logs"):
    """Capture Wi-Fi logs using nmcli and save to a timestamped file."""
    Path(outdir).mkdir(exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    outfile = Path(outdir) / f"log_{ts}.txt"

    try:
        result = subprocess.run(
            ["nmcli", "-f", "SSID,BSSID,SIGNAL,FREQ", "dev", "wifi"],
            capture_output=True, text=True, check=True
        )
        with open(outfile, "w") as f:
            f.write(result.stdout)
        return outfile
    except Exception as e:
        print("Capture failed:", e)
        return None
