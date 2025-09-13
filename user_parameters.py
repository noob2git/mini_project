# user_parameters.py
"""
User-editable parameters for Wi-Fi log collection
"""

# Wi-Fi interface (check with `iw dev`)
WIFI_INTERFACE = "wlo1"

# Duration of logging session (seconds)
DURATION = 10

# Interval between captures (seconds)
INTERVAL = DURATION

# Which log sources to enable
ENABLE_NMCLI = True
ENABLE_IW = True
ENABLE_TSHARK = True  # requires tshark installed

# Log base folder
LOG_BASE = "logs"
