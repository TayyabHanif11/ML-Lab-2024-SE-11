# Used Car Price Predictor (Lab 07)

Serves the Lab 06 multiple linear regression model (six cars, OLX Pakistan data) with FastAPI and a small website.

- `train_model.py` trains the model and saves it to `saved-model/` (model.joblib + notes)
- `api/` FastAPI: `GET /options`, `GET /health`, `POST /predict` (the website is served from `/`)
- `public/` index.html, styles.css, app.js

## Run locally
    pip install -r requirements.txt
    python train_model.py          # only if saved-model/ is missing
    uvicorn api.main:app --reload
Open http://127.0.0.1:8000 (API docs at /docs).

## Deploy (Vercel: Root Directory = Lab07, Framework = FastAPI)
New Web Service -> connect this GitHub repo -> Build: `pip install -r requirements.txt`
-> Start: `uvicorn api.main:app --host 0.0.0.0 --port $PORT`

Test accuracy of the model: MAE 1.24 lakh, R2 0.90 (see saved-model/metrics.json).

**Live app:** https://car-price-predictor-one-lime.vercel.app
**Author:** <Tayyab Hanif>, <2024-SE-11>
