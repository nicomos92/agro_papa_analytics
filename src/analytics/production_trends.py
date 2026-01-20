import pandas as pd
from sqlalchemy import create_engine

DATABASE_URL = "sqlite:///data/agro.db"

def production_over_time():
    engine = create_engine(DATABASE_URL)

    query = """
    SELECT
        Year,
        SUM(Value) AS total_production
    FROM produccion_papa_argentina
    WHERE Element = 'Production'
    GROUP BY Year
    ORDER BY Year
    """

    df = pd.read_sql(query, engine)
    return df
