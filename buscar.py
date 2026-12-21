"""Busca local de demonstração + chamada ao Azure AI Search.

Demonstração: índice invertido (palavra -> documentos) em indice-invertido.json.
Produção: defina AZURE_SEARCH_ENDPOINT e AZURE_SEARCH_KEY e use buscar_azure().
"""
import json
import os
import re

import requests


def buscar_local(consulta: str) -> list:
    indice = json.load(open("indice-invertido.json", encoding="utf-8"))
    pontos = {}
    for palavra in re.findall(r"[a-zà-ÿ0-9]+", consulta.lower()):
        for documento in indice.get(palavra, []):
            pontos[documento] = pontos.get(documento, 0) + 1
    return sorted(pontos.items(), key=lambda item: -item[1])


def buscar_azure(consulta: str) -> dict:
    endpoint = os.environ["AZURE_SEARCH_ENDPOINT"].rstrip("/")
    resposta = requests.post(
        f"{endpoint}/indexes/documentos-valquiria/docs/search?api-version=2024-07-01",
        headers={"api-key": os.environ["AZURE_SEARCH_KEY"]},
        json={"search": consulta, "queryType": "semantic",
              "semanticConfiguration": "semantica", "top": 3},
        timeout=60,
    )
    resposta.raise_for_status()
    return resposta.json()


if __name__ == "__main__":
    for consulta in ["qualificar leads no WhatsApp", "indexar documentos para RAG"]:
        print(consulta, "->", buscar_local(consulta))
