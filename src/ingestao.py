import os
import urllib.request
from google.cloud import bigquery

from src.config import (
    GCP_PROJECT_ID, REGION, BQ_DATASET_BRONZE,
    MESES_INGESTAO, NYC_TLC_BASE_URL, validar_config,
)

def _garantir_dataset(client: bigquery.Client, dataset_id: str):
    ref = f"{GCP_PROJECT_ID}.{dataset_id}"
    try:
        client.get_dataset(ref)
    except Exception:
        ds = bigquery.Dataset(ref)
        ds.location = REGION
        client.create_dataset(ds)
        print(f"  dataset criado: {dataset_id}")


def _baixar_parquet(mes: str, destino: str) -> str:
    url = NYC_TLC_BASE_URL.format(mes=mes)
    print(f"  baixando {url} ...")
    urllib.request.urlretrieve(url, destino)
    return destino


def ingerir():
    validar_config()
    client = bigquery.Client(project=GCP_PROJECT_ID)
    _garantir_dataset(client, BQ_DATASET_BRONZE)

    tabela = f"{GCP_PROJECT_ID}.{BQ_DATASET_BRONZE}.yellow_tripdata"
    for i, mes in enumerate(MESES_INGESTAO):
        arquivo = f"data/yellow_{mes}.parquet"
        _baixar_parquet(mes, arquivo)

        modo = ("WRITE_TRUNCATE" if i == 0 else "WRITE_APPEND")
        job_config = bigquery.LoadJobConfig(
            source_format=bigquery.SourceFormat.PARQUET,
            write_disposition=modo,
        )
        with open(arquivo, "rb") as f:
            job = client.load_table_from_file(f, tabela, job_config=job_config)
        job.result()  
        print(f"  {mes}: carregado ({modo})")
        os.remove(arquivo)  

    total = client.get_table(tabela).num_rows
    print(f"\nIngestão concluída. Tabela bronze com {total:,} linhas.")
    return total


if __name__ == "__main__":
    ingerir()