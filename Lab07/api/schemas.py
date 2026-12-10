from typing import Literal

from pydantic import BaseModel, Field

MODELS = ["Alto", "City IVTEC", "Civic", "Corolla GLI", "Cultus VXR", "Mehran VXR"]
ModelName = Literal["Alto", "City IVTEC", "Civic", "Corolla GLI", "Cultus VXR", "Mehran VXR"]


class CarRequest(BaseModel):
    model: ModelName
    year: int = Field(ge=2005, le=2018, description="Model year, 2005-2018")
    km_driven: float = Field(ge=1000, le=300000, description="Kilometres driven, 1,000-300,000")
    fuel: Literal["Petrol", "CNG"]


class PredictionResponse(BaseModel):
    estimated_price_lakh: float
    estimated_price_pkr: int
    typical_error_lakh: float
    low_lakh: float
    high_lakh: float
    note: str
