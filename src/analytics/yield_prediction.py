import pandas as pd
from sqlalchemy import create_engine
from sklearn.linear_model import LinearRegression
import numpy as np

DATABASE_URL = "sqlite:///data/agro.db"

def predict_yield(years_ahead=5):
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

    X = df[["Year"]]
    y = df["yield_ton_per_ha"]

    model = LinearRegression()
    model.fit(X, y)

    last_year = df["Year"].max()
    future_years = np.arange(last_year + 1, last_year + years_ahead + 1)

    predictions = model.predict(future_years.reshape(-1, 1))

    forecast_df = pd.DataFrame({
        "Year": future_years,
        "predicted_yield_ton_per_ha": predictions
    })

    return df, forecast_df
