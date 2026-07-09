import os
from dotenv import load_dotenv

load_dotenv()

GCP_PROJECT_ID = os.environ.get("GCP_PROJECT_ID")
REGION = os.environ.get("GCP_REGION", "US")

BQ_DATASET_BRONZE = "taxi_bronze"
BQ_DATASET_SILVER = "taxi_silver"
BQ_DATASET_GOLD = "taxi_gold"

MESES_INGESTAO = ["2024-01", "2024-02", "2024-03"]

NYC_TLC_BASE_URL = (
    "https://d37ci6vzurychx.cloudfront.net/trip-data/"
    "yellow_tripdata_{mes}.parquet"
)

def validar_config():
    if not GCP_PROJECT_ID:
        raise ValueError("Variável GCP_PROJECT_ID faltando no .env")
    return True

