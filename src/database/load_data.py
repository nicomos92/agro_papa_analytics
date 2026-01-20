import pandas as pd
from sqlalchemy import create_engine

DATABASE_URL = "sqlite:///data/agro.db"

def load_dataframe(df, table_name):
    engine = create_engine(DATABASE_URL)
    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )
