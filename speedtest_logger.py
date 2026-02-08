import csv
import os
import time
from datetime import datetime

import speedtest


LOG_FILE = "speedtest_log.csv"
INTERVAL_SECONDS = 15 * 60


def run_speedtest():
    st = speedtest.Speedtest()
    st.get_best_server()
    download_mbps = st.download() / 1_000_000
    upload_mbps = st.upload() / 1_000_000
    return round(download_mbps, 2), round(upload_mbps, 2)


def log_result(timestamp, download, upload):
    file_exists = os.path.isfile(LOG_FILE)
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["datetime", "download_mbps", "upload_mbps"])
        writer.writerow([timestamp, download, upload])


def main():
    print(f"Speed test logger started. Logging to {LOG_FILE} every 15 minutes.")
    print("Press Ctrl+C to stop.\n")
    while True:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] Running speed test...", end=" ", flush=True)
        try:
            download, upload = run_speedtest()
            log_result(timestamp, download, upload)
            print(f"Download: {download} Mbps | Upload: {upload} Mbps")
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(INTERVAL_SECONDS)


if __name__ == "__main__":
    main()
