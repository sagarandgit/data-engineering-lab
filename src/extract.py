import json
import requests
from datetime import datetime
from pathlib import Path


# 1. Define the API endpoint
API_URL = (
    "https://api.open-meteo.com/v1/forecast"
    "?latitude=28.61&longitude=77.23"
    "&current_weather=true"
)


def fetch_weather_data(url: str) -> dict:
    """
    Fetch data from the Open-Meteo API.
    Returns the response as a Python dictionary.
    """
    response = requests.get(url, timeout=10)
    response.raise_for_status()  # Fail fast if API call breaks
    return response.json()


def save_raw_data(data: dict) -> None:
    """
    Save raw API response to data/raw with a timestamped filename.
    """
    raw_data_dir = Path("data/raw")
    raw_data_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    file_path = raw_data_dir / f"weather_raw_{timestamp}.json"

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print(f"Raw data saved to: {file_path}")


def main():
    print("Starting data extraction...")

    data = fetch_weather_data(API_URL)

    # Print top-level structure for inspection
    print("Top-level keys in API response:")
    print(list(data.keys()))

    save_raw_data(data)

    print("Data extraction completed successfully.")


if __name__ == "__main__":
    main()
