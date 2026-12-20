from datetime import datetime, timedelta, timezone

import requests
from airflow.sdk import dag, task
from google.cloud import bigquery

from aula07 import fim_utc

TABELA_DESTINO = "exercicio-7.2-Jonas-Cecilio"


@dag(dag_id=TABELA_DESTINO, schedule=None, catchup=False)
def pipeline():
    @task
    def extrair():
        url_api = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"
        parametros = {"vs_currency": "usd", "days": 8, "precision": 6}
        resposta = requests.get(url_api, params=parametros, timeout=5)
        resposta.raise_for_status()
        return resposta.json()

    @task
    def transformar(dados):
        fim = fim_utc()
        inicio = fim - timedelta(days=7)
        por_dia = {}
        for instante_ms, preco in sorted(dados["prices"]):
            dia = datetime.fromtimestamp(instante_ms / 1000, tz=timezone.utc).date()
            if inicio <= dia < fim:
                por_dia[dia.isoformat()] = preco
        linhas = []
        for dia, preco in sorted(por_dia.items()):
            linhas.append({"dia": dia, "preco_usd": preco})
        return linhas

    @task
    def publicar(linhas):
        client = bigquery.Client(
            project="idp-airflow-lab-2026",
            location="us-central1"
        )
        configuracao = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
        job = client.load_table_from_json(linhas, TABELA_DESTINO, job_config=configuracao)
        job.result()

    publicar(transformar(extrair()))


pipeline()
