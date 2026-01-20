import requests
import zipfile
from pathlib import Path

FAOSTAT_BULK_URL = (
    "https://fenixservices.fao.org/faostat/static/bulkdownloads/"
    "Production_Crops_Livestock_E_All_Data_(Normalized).zip"
)

def download_and_extract_faostat(dest_dir="data/external"):
    dest_path = Path(dest_dir)
    dest_path.mkdir(parents=True, exist_ok=True)

    zip_path = dest_path / "faostat_production.zip"

    response = requests.get(FAOSTAT_BULK_URL, stream=True)
    response.raise_for_status()

    with open(zip_path, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)

    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(dest_path)

    return dest_path
