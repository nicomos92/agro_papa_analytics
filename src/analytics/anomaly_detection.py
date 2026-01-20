import pandas as pd
from sqlalchemy import create_engine

DATABASE_URL = "sqlite:///data/agro.db"

def detect_yield_anomalies(threshold=2):
    engine = create_engine(DATABASE_URL)

    query = """
    SELECT
        Year,
        SUM(CASE WHEN Element = 'Production' THEN Value END) AS production,
        SUM(CASE WHEN Element = 'Area harvested' THEN Value END) AS area
    FROM produccion_papa_argentina
    GROUP BY Year
    ORDER BY Year
    """

    df = pd.read_sql(query, engine)
    df["yield_ton_per_ha"] = df["production"] / df["area"]

    mean_yield = df["yield_ton_per_ha"].mean()
    std_yield = df["yield_ton_per_ha"].std()

    df["z_score"] = (df["yield_ton_per_ha"] - mean_yield) / std_yield
    df["is_anomaly"] = df["z_score"].abs() > threshold

    return df
