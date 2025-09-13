from fastapi import APIRouter
from app.services import nasa_power, calculations

router = APIRouter()

@router.get("/flood-management")
def flood_management(lat: float, lon: float, start: str = "2025-09-01", end: str = "2025-09-10"):
    
    try:
        data = nasa_power.get_power_data(lat, lon, start, end)
        risk = calculations.compute_flood_risk(data)
        return {"location": {"lat": lat, "lon": lon}, "flood_risk": risk, "climate_data": data}
    except Exception as e:
        return {"error": str(e)}
