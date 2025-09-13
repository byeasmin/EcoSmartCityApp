def compute_carbon_footprint(data: dict):
    daily = data.get("properties", {}).get("parameter", {})
    t2m = list(daily.get("T2M", {}).values())
    if not t2m:
        return None
    avg_temp = sum(t2m) / len(t2m)
    return round(avg_temp * 1.2, 2)


def compute_flood_risk(data: dict):
    
    prec = list(data.get("properties", {}).get("parameter", {}).get("PRECTOT", {}).values())
    if not prec:
        return "unknown"
    avg_prec = sum(prec) / len(prec)
    if avg_prec > 50:
        return "High"
    elif avg_prec > 20:
        return "Medium"
    else:
        return "Low"


def compute_eco_score(carbon: float, flood_risk: float, health_index: float):
    base = 100 - carbon * 0.3 - flood_risk * 20 + health_index * 30
    return max(0, min(100, round(base, 2)))
