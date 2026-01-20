import requests
from pathlib import Path

def download_file(url, output_path):
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; AgroAnalytics/1.0)",
        "Accept": "application/json"
    }

    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()

    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        f.write(response.text)

    print("[OK] Datos FAOSTAT descargados correctamente")
