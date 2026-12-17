import json
from pathlib import Path


def carregar_config(caminho_config: Path) -> dict:
    if not caminho_config.exists():
        raise FileNotFoundError(f"Arquivo de configuração não encontrado: {caminho_config}")
    with caminho_config.open("r", encoding="utf-8") as f:
        return json.load(f)


def montar_mapa_extensoes(config: dict) -> dict[str, str]:
    mapa = {}
    for categoria, extensoes in config.get("categorias", {}).items():
        for ext in extensoes:
            mapa[ext.lower()] = categoria
    return mapa
