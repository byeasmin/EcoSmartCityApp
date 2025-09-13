from fastapi import FastAPI
from app.routers import carbon, ai_intelligence, urban_health, urban_planning, flood_management, eco_score

app = FastAPI(title="Eco Smart City Backend", version="1.0")





# Routers
app.include_router(carbon.router, prefix="/api", tags=["Carbon Footprint"])
app.include_router(ai_intelligence.router, prefix="/api", tags=["AI Intelligence"])
app.include_router(urban_health.router, prefix="/api", tags=["Urban Health"])
app.include_router(urban_planning.router, prefix="/api", tags=["Urban Planning"])
app.include_router(flood_management.router, prefix="/api", tags=["Flood Management"])
app.include_router(eco_score.router, prefix="/api", tags=["Eco Score"])




@app.get("/")
def root():
    return {"message": "Eco Smart City Backend is running!"}
