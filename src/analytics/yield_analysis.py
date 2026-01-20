import pandas as pd
from sqlalchemy import create_engine

DATABASE_URL = "sqlite:///data/agro.db"

def yield_over_time():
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

    return df
