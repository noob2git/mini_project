"""
main.py
Entrypoint for Wi-Fi log collection
"""

from logger import run_session

def main():
    folder = run_session()
    print(f"[INFO] Logs available in: {folder}")

if __name__ == "__main__":
    main()
