from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from jinja2 import Environment, FileSystemLoader
from pydantic import BaseModel
from typing import Dict, Any

import pandas as pd
import pickle

app = FastAPI()
templates = Environment(loader=FileSystemLoader("templates"))

# --- Modeli yükle ---
with open("house_price_ridge.pkl", "rb") as f:
    saved = pickle.load(f)

model = saved["pipeline"]        # pipeline anahtarını kullanıyorsun knk
feature_names = saved["feature_names"]

class HouseInput(BaseModel):
    # Kolon adı string olacak → Dict[str, Any]
    features: Dict[str, Any]

def make_dataframe_from_features(features: Dict[str, Any]) -> pd.DataFrame:
    """
    Kullanıcının gönderdiği feature dict'ini,
    eğittiğimiz modelin beklediği kolonlara göre hizalıyoruz.
    Eksik kalan kolonlar None ile dolduruluyor.
    """
    row = {col: features.get(col, None) for col in feature_names}
    df = pd.DataFrame([row])
    return df

@app.get("/", response_class=HTMLResponse)
def root(request: Request):
    template = templates.get_template("index.html")
    return HTMLResponse(content=template.render(request=request))

@app.post("/predict")
def predict_price(request: HouseInput):
    df = make_dataframe_from_features(request.features)
    pred = model.predict(df)[0]  # Pipeline'a direkt gönderiyoruz
    return {"predicted_price": float(pred)}
