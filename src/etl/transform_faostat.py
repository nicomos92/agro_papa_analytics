import pandas as pd
from pathlib import Path

def filter_potato_argentina(data_dir="data/external"):
    csv_path = Path(data_dir) / "Production_Crops_Livestock_E_All_Data_(Normalized).csv"

    df = pd.read_csv(csv_path, encoding="latin1")

    df_filtered = df[
        (df["Area"] == "Argentina") &
        (df["Item"] == "Potatoes")
    ]

    df_filtered = df_filtered[[
        "Area",
        "Item",
        "Year",
        "Element",
        "Value",
        "Unit"
    ]]

    output_path = Path("data/processed/produccion_papa_arg.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    df_filtered.to_csv(output_path, index=False)

    return df_filtered
