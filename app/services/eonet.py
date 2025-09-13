import requests

BASE_URL = "https://eonet.gsfc.nasa.gov/api/v3/events"

def get_recent_events(days: int = 30, category: str = None):
    params = {"days": days}
    if category:
        params["category"] = category
    resp = requests.get(BASE_URL, params=params)
    resp.raise_for_status()
    return resp.json().get("events", [])
