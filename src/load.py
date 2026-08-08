import pandas as pd
import duckdb
from pathlib import Path

def load():
    # Llegir el CSV transformat
    df = pd.read_csv("data/processed/biblioteques.csv")
    
    # Connectar a DuckDB
    Path("data/processed").mkdir(parents=True, exist_ok=True)
    conn = duckdb.connect("data/processed/biblioteques.duckdb")
    
    # BRONZE — dades en brut tal com vénen
    conn.execute("DROP TABLE IF EXISTS bronze_biblioteques")
    conn.execute("""
        CREATE TABLE bronze_biblioteques AS
        SELECT * FROM df
    """)
    print(f"Bronze: {conn.execute('SELECT COUNT(*) FROM bronze_biblioteques').fetchone()[0]} files carregades")
    
    # SILVER — dades netes i estandarditzades
    conn.execute("DROP TABLE IF EXISTS silver_biblioteques")
    conn.execute("""
        CREATE TABLE silver_biblioteques AS
        SELECT
            idequipament,
            nom,
            comarca,
            poblacio,
            CAST(latitud AS FLOAT) as latitud,
            CAST(longitud AS FLOAT) as longitud,
            telefon1,
            email
        FROM bronze_biblioteques
        WHERE latitud IS NOT NULL
        AND longitud IS NOT NULL
        AND nom IS NOT NULL
        AND comarca IS NOT NULL
    """)
    print(f"Silver: {conn.execute('SELECT COUNT(*) FROM silver_biblioteques').fetchone()[0]} files netes")
    
    # GOLD — taula final per a Power BI
    conn.execute("DROP TABLE IF EXISTS gold_biblioteques")
    conn.execute("""
        CREATE TABLE gold_biblioteques AS
        SELECT
            idequipament,
            nom,
            comarca,
            poblacio,
            latitud,
            longitud,
            telefon1,
            email,
            COUNT(*) OVER (PARTITION BY comarca) as num_biblioteques_comarca
        FROM silver_biblioteques
        ORDER BY comarca, nom
    """)
    print(f"Gold: {conn.execute('SELECT COUNT(*) FROM gold_biblioteques').fetchone()[0]} files finals")
    
    conn.close()

def export_csv():
    conn = duckdb.connect("data/processed/biblioteques.duckdb")
    df = conn.execute("SELECT * FROM gold_biblioteques").df()
    df.to_csv("data/processed/biblioteques_gold.csv", index=False, encoding="utf-8")
    conn.close()
    print(f"CSV Gold exportat amb {len(df)} files")

if __name__ == "__main__":
    load()
    export_csv()