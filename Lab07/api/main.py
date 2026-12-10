import logging
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from . import service
from .schemas import CarRequest, PredictionResponse

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("car-api")

app = FastAPI(title="Used Car Price Predictor", description="Lab 07: serves the Lab 06 model")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


@app.on_event("startup")
def startup() -> None:
    service.load()
    log.info("model loaded")


@app.get("/health")
def health():
    return {"status": "ok" if service.is_ready() else "model not loaded"}


@app.get("/options")
def options():
    return service.options()


@app.post("/predict", response_model=PredictionResponse)
def predict(car: CarRequest):
    result = service.predict(car.model, car.year, car.km_driven, car.fuel)
    log.info("predict %s %s %s km %s -> %s lakh", car.model, car.year, car.km_driven, car.fuel,
             result["estimated_price_lakh"])
    return result


# the website itself (served from the same URL, so one deployment is enough)
UI = Path(__file__).resolve().parent.parent / "ui"
app.mount("/", StaticFiles(directory=UI, html=True), name="ui")
