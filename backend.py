from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import random

app = FastAPI()


# Dummy sensor data
class SensorData(BaseModel):
    mq2_gas: float
    temperature: float
    humidity: float
    ir_fire: bool
    camera_frame_url: Optional[str] = None
    youtube_video_id: Optional[str] = None


# Dummy fire prediction result
class PredictionResult(BaseModel):
    iot_fire_prediction: str
    yolo_fire_prediction: str
    is_fire_active: bool
    vlm_output: str


@app.get("/sensor-data", response_model=SensorData)
def get_sensor_data():
    return {
        "mq2_gas": round(random.uniform(200, 800), 2),
        "temperature": round(random.uniform(20, 40), 2),
        "humidity": round(random.uniform(30, 80), 2),
        "ir_fire": random.choice([True, False]),
        "camera_frame_url": None,
        "youtube_video_id": "qfHSDPMyWt4",  # Your indoor video
    }


@app.get("/fire-prediction", response_model=PredictionResult)
def get_fire_prediction():
    iot_pred = random.choice(["Low Risk", "Medium Risk", "High Risk"])
    yolo_pred = random.choice(["Fire Detected", "No Fire"])
    is_fire = True if yolo_pred == "Fire Detected" else False
    vlm_output = (
        "Smoke detected, possible fire hazard" if is_fire else "No fire hazard detected"
    )
    return {
        "iot_fire_prediction": iot_pred,
        "yolo_fire_prediction": yolo_pred,
        "is_fire_active": is_fire,
        "vlm_output": vlm_output,
    }
