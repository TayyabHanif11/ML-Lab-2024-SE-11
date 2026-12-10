"""Train the Lab 6 model (Age, KM_k, CNG + one-hot Model) and save it with joblib.
Run once from the project folder:  python train_model.py
"""
import json
import platform
from datetime import date
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

ROOT = Path(__file__).parent
CSV = ROOT / "pakistan_used_cars_clean.csv"
OUT = ROOT / "saved-model"
OUT.mkdir(exist_ok=True)

KEEP = ["Mehran VXR", "Alto", "Cultus VXR", "City IVTEC", "Civic VTi Oriel Prosmatec", "Corolla GLI"]

df = pd.read_csv(CSV)
cars = df[
    df["Model"].isin(KEEP)
    & (df["Transaction Type"] == "Cash")
    & df["Year"].between(2005, 2018)
    & df["Fuel"].isin(["Petrol", "CNG"])
    & df["Price_lakh"].between(1, 40)
    & df["KMs Driven"].between(1000, 300000)
].copy()
cars["Model"] = cars["Model"].replace("Civic VTi Oriel Prosmatec", "Civic")
cars["KM_k"] = cars["KMs Driven"] / 1000
cars["CNG"] = (cars["Fuel"] == "CNG").astype(int)

X = cars[["Age", "KM_k", "CNG", "Model"]]
y = cars["Price_lakh"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# preparation (one-hot, first model dropped = Alto) + Linear Regression, in ONE pipeline
prep = ColumnTransformer(
    [("model_onehot", OneHotEncoder(drop="first", handle_unknown="error", sparse_output=False), ["Model"])],
    remainder="passthrough",
)
pipeline = Pipeline([("prep", prep), ("lr", LinearRegression())])
pipeline.fit(X_train, y_train)

pred = pipeline.predict(X_test)
metrics = {
    "test_ads": int(len(X_test)),
    "train_ads": int(len(X_train)),
    "test_MAE_lakh": round(float(mean_absolute_error(y_test, pred)), 3),
    "test_RMSE_lakh": round(float(np.sqrt(mean_squared_error(y_test, pred))), 3),
    "test_R2": round(float(r2_score(y_test, pred)), 3),
}
print("metrics:", metrics)

joblib.dump(pipeline, OUT / "model.joblib")

metadata = {
    "name": "Used car price model (Lab 06, multiple linear regression)",
    "saved_on": str(date.today()),
    "source_data": "pakistan_used_cars_clean.csv (OLX Pakistan ads, Open Data Pakistan 2021)",
    "training": "train_model.py: 80/20 split, random_state=42, OneHotEncoder(drop=first) + LinearRegression",
    "reference_year_for_age": 2020,
    "python": platform.python_version(),
    "scikit-learn": sklearn.__version__,
    "numpy": np.__version__,
    "pandas": pd.__version__,
    "joblib": joblib.__version__,
}
input_schema = {
    "year": "integer, 2005-2018 (Age = 2020 - year)",
    "km_driven": "number, 1000-300000",
    "fuel": ["Petrol", "CNG"],
    "model": sorted(cars["Model"].unique().tolist()),
}
(OUT / "metadata.json").write_text(json.dumps(metadata, indent=2))
(OUT / "input_schema.json").write_text(json.dumps(input_schema, indent=2))
(OUT / "metrics.json").write_text(json.dumps(metrics, indent=2))
print("saved to", OUT)
