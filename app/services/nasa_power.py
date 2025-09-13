import requests

BASE_URL = "https://power.larc.nasa.gov/api/temporal/daily/point"

def get_power_data(lat: float, lon: float, start: str, end: str):
    
    params = {
        "start": start.replace("-", ""),
        "end": end.replace("-", ""),
        "latitude": lat,
        "longitude": lon,
        "parameters": "T2M,PRECTOT,ALLSKY_SFC_SW_DWN,WS2M,RH2M",
        "community": "AG",
        "format": "JSON"
    }
    resp = requests.get(BASE_URL, params=params)
    resp.raise_for_status()
    return resp.json()
