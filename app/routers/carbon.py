from fastapi import APIRouter, Query
from app.services import nasa_power, calculations

router = APIRouter()

@router.get("/carbon-footprint")
def carbon_footprint(lat: float, lon: float, start: str = "2025-01-01", end: str = "2025-01-10"):

    try:
        data = nasa_power.get_power_data(lat, lon, start, end)
        score = calculations.compute_carbon_footprint(data)
        return {"location": {"lat": lat, "lon": lon}, "carbon_footprint": score, "raw_data": data}
    except Exception as e:
        return {"error": str(e)}

