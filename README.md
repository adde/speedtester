# Speedtester

A Python script that periodically measures your internet download and upload speeds and logs the results to a CSV file.

## How It Works

The script runs a speed test every 15 minutes using [speedtest-cli](https://github.com/sivel/speedtest-cli), recording the timestamp, download speed (Mbps), and upload speed (Mbps) to `speedtest_log.csv`.

## Setup

```sh
pip install -r requirements.txt
```

## Usage

```sh
python speedtest_logger.py
```

The script runs continuously and logs results every 15 minutes. Press `Ctrl+C` to stop.

## Output

Results are appended to `speedtest_log.csv` with the following columns:

| Column | Description |
|---|---|
| `datetime` | Timestamp of the test |
| `download_mbps` | Download speed in Mbps |
| `upload_mbps` | Upload speed in Mbps |
