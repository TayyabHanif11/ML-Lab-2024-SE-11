import json
from pathlib import Path

import joblib
import pandas as pd

BASE = Path(__file__).resolve().parent.parent / "saved-model"
REFERENCE_YEAR = 2020  # Age = 2020 - Year, exactly as in the labs

_pipeline = None
_metrics = None


def load():
    """Open the saved model once, when the app starts."""
    global _pipeline, _metrics
    _pipeline = joblib.load(BASE / "model.joblib")
    _metrics = json.loads((BASE / "metrics.json").read_text())


def _ensure():
    if _pipeline is None:
        load()


def is_ready() -> bool:
    _ensure()
    return _pipeline is not None


def options() -> dict:
    return json.loads((BASE / "input_schema.json").read_text())


def predict(model: str, year: int, km_driven: float, fuel: str) -> dict:
    _ensure()
    row = pd.DataFrame(
        {
            "Age": [REFERENCE_YEAR - year],
            "KM_k": [km_driven / 1000],
            "CNG": [1 if fuel == "CNG" else 0],
            "Model": [model],
        }
    )
    price = float(_pipeline.predict(row)[0])
    mae = _metrics["test_MAE_lakh"]
    note = f"A typical estimate is off by about {mae} lakh. Based on 2005-2018 OLX ads for these six models only."
    if price < 0.5:
        note += " The straight-line model gives a very low value for this car; treat it with caution."
    price = max(price, 0.0)
    return {
        "estimated_price_lakh": round(price, 2),
        "estimated_price_pkr": int(round(price * 100000)),
        "typical_error_lakh": mae,
        "low_lakh": round(max(price - mae, 0.0), 2),
        "high_lakh": round(price + mae, 2),
        "note": note,
    }
