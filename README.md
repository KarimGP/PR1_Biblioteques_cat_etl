# Xarxa de Biblioteques de Catalunya
Pipeline ETL complet que extreu 898 biblioteques de l'API de Transparència Catalunya, les transforma amb Python i DuckDB i les visualitza amb Power BI.

## Dashboard
<img width="1151" height="647" alt="Dashboard_biblioteques _cat" src="https://github.com/user-attachments/assets/7c1c9f57-045a-4e60-81bf-cad44965052b" />

Enllaç BI: https://app.powerbi.com/view?r=eyJrIjoiOGE0YjFkMTUtY2VhNS00M2M2LWJiYjEtMTE5MjI0YzhhY2NlIiwidCI6IjE2MDMzYWMxLTJiNWMtNDMzMC1hYjM1LTM3YTY5OGIyZmQ0MSIsImMiOjl9

## Arquitectura
API Transparència Catalunya → Python + Pandas → DuckDB Bronze → DuckDB Silver → DuckDB Gold → CSV → Power BI

## Tecnologies
- Python + Pandas
- DuckDB amb arquitectura Bronze/Silver/Gold
- Power BI dashboard interactiu
- Windows Task Scheduler per automatització

## KPIs del dashboard
- 898 biblioteques de Catalunya
- 43 comarques
- 386 municipis
- Mapa geogràfic interactiu
- Gràfic de barres per comarca
- Filtres per comarca, municipi i biblioteca

## Com executar
pip install pandas duckdb requests openpyxl
python src/run_pipeline.py

## Font de dades
API de Transparència Catalunya
https://analisi.transparenciacatalunya.cat/resource/8gmd-gz7i.json
