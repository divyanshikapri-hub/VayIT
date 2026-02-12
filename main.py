from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict

app = FastAPI()

# Temporary in-memory storage
shuttles: Dict[int, dict] = {}

# Data model for shuttle location
class ShuttleLocation(BaseModel):
    shuttle_id: int
    shuttle_type: str   # mens / ladies
    latitude: float
    longitude: float


# Driver updates shuttle location
@app.post("/update_location")
def update_location(data: ShuttleLocation):
    shuttles[data.shuttle_id] = {
        "type": data.shuttle_type,
        "latitude": data.latitude,
        "longitude": data.longitude
    }
    return {"message": "Location updated"}


# Student gets all shuttle locations
@app.get("/get_all_shuttles")
def get_all_shuttles():
    return shuttles


# Student filters shuttle by type
@app.get("/get_shuttle_by_type/{shuttle_type}")
def get_shuttle_by_type(shuttle_type: str):
    result = {}

    for sid, info in shuttles.items():
        if info["type"].lower() == shuttle_type.lower():
            result[sid] = info

    return result
