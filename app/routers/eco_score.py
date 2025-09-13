from fastapi import APIRouter
from app.services import calculations

router = APIRouter()

@router.get("/eco-score")
def eco_score(carbon: float = 50, flood_risk: float = 0.3, health_index: float = 0.7):
    
    try:
        score = calculations.compute_eco_score(carbon, flood_risk, health_index)
        return {"eco_score": score, "details": {"carbon": carbon, "flood_risk": flood_risk, "health_index": health_index}}
    except Exception as e:
        return {"error": str(e)}
