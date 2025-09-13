from fastapi import APIRouter
from app.services import gibs

router = APIRouter()

@router.get("/urban-planning")
def urban_planning(lat: float, lon: float, date: str = "2025-09-01"):
    
    
    try:
        url = gibs.get_gibs_map(lat, lon, date)
        return {"lat": lat, "lon": lon, "date": date, "gibs_map_url": url}
    except Exception as e:
        return {"error": str(e)}
