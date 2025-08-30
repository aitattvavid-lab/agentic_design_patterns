import logging
import requests

def fetch_temperature(lat: float, lon: float) -> float:
    """Gets the current temperature in Celsius for a given latitude and longitude."""
    logging.info(f"Calling Weather API for lat={lat}, lon={lon}...")
    base_url = "https://api.open-meteo.com/v1/forecast"
    params = {"latitude": lat, "longitude": lon, "current": "temperature_2m"}
    resp = requests.get(base_url, params=params, timeout=20)
    resp.raise_for_status()
    data = resp.json()
    return float(data["current"]["temperature_2m"])
