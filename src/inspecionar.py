from google.cloud import bigquery
from src.config import GCP_PROJECT_ID, BQ_DATASET_BRONZE

TABELA = f"{GCP_PROJECT_ID}.{BQ_DATASET_BRONZE}.yellow_tripdata"


def inspecionar():
    client = bigquery.Client(project=GCP_PROJECT_ID)
    tabela = client.get_table(TABELA)
    print(f"Tabela: {TABELA}")
    print(f"Linhas: {tabela.num_rows:,}")
    print(f"Tamanho: {tabela.num_bytes / 1024**2:.1f} MB\n")

    print("Colunas:")
    for campo in tabela.schema:
        print(f"  {campo.name:25s} {campo.field_type}")

    print("\nAmostra:")
    query = f"""
        SELECT
            tpep_pickup_datetime,
            tpep_dropoff_datetime,
            passenger_count,
            trip_distance,
            fare_amount,
            total_amount,
            payment_type
        FROM `{TABELA}`
        LIMIT 3
    """
    for linha in client.query(query).result():
        print(f"  {dict(linha)}")


if __name__ == "__main__":
    inspecionar()