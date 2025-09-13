from fastapi import APIRouter
from app.services import sedac

router = APIRouter()

@router.get("/urban-health")
def urban_health(city: str = "Dhaka"):
    
    try:
        data = sedac.get_health_data(city)
        return {"city": city, "health_indicators": data}
    except Exception as e:
        return {"error": str(e)}
