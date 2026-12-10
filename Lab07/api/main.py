import logging
import os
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


# The website lives in public/. On Vercel the platform serves public/ itself;
# on a normal server (or on your laptop) FastAPI serves it from the same URL.
if not os.environ.get("VERCEL"):
    PUBLIC = Path(__file__).resolve().parent.parent / "public"
    app.mount("/", StaticFiles(directory=PUBLIC, html=True), name="ui")
