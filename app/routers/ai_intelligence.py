from fastapi import APIRouter
from app.services import eonet

router = APIRouter()

@router.get("/ai-intelligence")
def ai_intelligence(days: int = 30, category: str = "wildfires"):
    
    try:
        events = eonet.get_recent_events(days=days, category=category)
        return {"category": category, "days": days, "events": events}
    except Exception as e:
        return {"error": str(e)}
