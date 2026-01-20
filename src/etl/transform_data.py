import json
import pandas as pd
from pathlib import Path

def clean_production_data(path):
    path = Path(path)

    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    df = pd.DataFrame(raw["data"])

    df = df.rename(columns={
        "year": "campaña",
        "value": "produccion_tn"
    })

    df = df[["campaña", "produccion_tn"]]
    df = df.dropna()

    return df
