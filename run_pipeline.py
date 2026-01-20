from src.ingestion.download_faostat_bulk import download_and_extract_faostat
from src.etl.transform_faostat import filter_potato_argentina
from src.database.load_data import load_dataframe

def run():
    download_and_extract_faostat()
    df = filter_potato_argentina()
    load_dataframe(df, "produccion_papa_argentina")

if __name__ == "__main__":
    run()
