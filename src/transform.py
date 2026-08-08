import json
import pandas as pd
from pathlib import Path

def transform():
    with open("data/raw/equipaments.json", encoding="utf-8") as f:
        data = json.load(f)

    df = pd.DataFrame(data)
    df_bib = df[df["categoria"] == "Cultura|Biblioteques||"].copy()

    columnes_utils = [
        "idequipament", "nom", "via", "num", "cpostal",
        "poblacio", "comarca", "telefon1", "email",
        "latitud", "longitud", "data_modificacio"
    ]
    df_bib = df_bib[columnes_utils]

    df_bib["latitud"] = pd.to_numeric(df_bib["latitud"], errors="coerce")
    df_bib["longitud"] = pd.to_numeric(df_bib["longitud"], errors="coerce")

    Path("data/processed").mkdir(parents=True, exist_ok=True)
    df_bib.to_csv("data/processed/biblioteques.csv", index=False, encoding="utf-8")

    print(f"Guardades {len(df_bib)} biblioteques a data/processed/biblioteques.csv")
    return df_bib

if __name__ == "__main__":
    transform()
    