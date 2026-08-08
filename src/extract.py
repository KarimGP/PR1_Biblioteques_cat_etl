import requests
import json
from pathlib import Path

URL = "https://analisi.transparenciacatalunya.cat/resource/8gmd-gz7i.json"

def extract(limit=50000):
    params = {"$limit": limit}
    response = requests.get(URL, params=params)
    response.raise_for_status()  # llança error si falla la crida
    data = response.json()
    
    Path("data/raw").mkdir(parents=True, exist_ok=True)
    with open("data/raw/equipaments.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"Descarregats {len(data)} registres")
    return data

if __name__ == "__main__":
    extract()