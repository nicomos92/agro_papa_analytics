import sys
from pathlib import Path

# Agregar src al PYTHONPATH
ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))

import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from analytics.production_trends import production_over_time
from analytics.yield_analysis import yield_over_time
from analytics.anomaly_detection import detect_yield_anomalies
from analytics.yield_prediction import predict_yield

st.set_page_config(
    page_title="Agro Analytics – Papa",
    layout="wide"
)

st.title("📊 Análisis productivo de papa – Argentina")

st.markdown("""
Este tablero presenta un análisis histórico, eficiencia productiva,
detección de anomalías y proyección futura para la producción de papa.
""")

# ─────────────────────────────
# Producción histórica
# ─────────────────────────────
st.header("📈 Producción histórica")

df_prod = production_over_time()
st.line_chart(df_prod.set_index("Year"))

# ─────────────────────────────
# Rendimiento
# ─────────────────────────────
st.header("🌱 Rendimiento (tn/ha)")

df_yield = yield_over_time()
st.line_chart(df_yield.set_index("Year")["yield_ton_per_ha"])

# ─────────────────────────────
# Anomalías
# ─────────────────────────────
st.header("🚨 Años anómalos")

df_anom = detect_yield_anomalies()
st.dataframe(
    df_anom[df_anom["is_anomaly"]][
        ["Year", "yield_ton_per_ha", "z_score"]
    ]
)

# ─────────────────────────────
# Predicción
# ─────────────────────────────
st.header("🔮 Proyección de rendimiento")

historical, forecast = predict_yield()

df_forecast = pd.concat([
    historical[["Year", "yield_ton_per_ha"]].rename(
        columns={"yield_ton_per_ha": "Rendimiento"}
    ),
    forecast.rename(
        columns={"predicted_yield_ton_per_ha": "Rendimiento"}
    )
])

st.line_chart(df_forecast.set_index("Year"))
