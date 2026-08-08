from extract import extract
from transform import transform
from load import load, export_csv

def run_pipeline():
    print("=== Pas 1/4: Extract ===")
    extract()

    print("=== Pas 2/4: Transform ===")
    transform()

    print("=== Pas 3/4: Load ===")
    load()

    print("=== Pas 4/4: Export CSV per Power BI ===")
    export_csv()

    print("Pipeline completat correctament")

if __name__ == "__main__":
    run_pipeline()