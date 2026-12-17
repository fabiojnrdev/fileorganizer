import json
import shutil
from datetime import datetime
from pathlib import Path

from organizer.rules import montar_mapa_extensoes

LOG_FILENAME = ".organizer_log.json"


def _gerar_caminho_unico(destino: Path) -> Path:
    """Se já existir um arquivo com o mesmo nome, adiciona (1), (2), etc."""
    if not destino.exists():
        return destino

    stem = destino.stem
    suffix = destino.suffix
    contador = 1
    while True:
        candidato = destino.parent / f"{stem} ({contador}){suffix}"
        if not candidato.exists():
            return candidato
        contador += 1


def organizar_pasta(pasta_alvo: Path, config: dict, dry_run: bool = False) -> list[dict]:
    if not pasta_alvo.exists() or not pasta_alvo.is_dir():
        raise NotADirectoryError(f"Pasta inválida: {pasta_alvo}")

    mapa_ext = montar_mapa_extensoes(config)
    ignoradas = {ext.lower() for ext in config.get("extensoes_ignoradas", [])}
    pasta_outros = config.get("pasta_outros", "Outros")
    movimentos = []

    for item in pasta_alvo.iterdir():
        # Ignora subpastas e arquivos ocultos/de log
        if not item.is_file() or item.name == LOG_FILENAME:
            continue

        ext = item.suffix.lower()
        if ext in ignoradas:
            print(f"[IGNORADO] {item.name} (arquivo temporário)")
            continue

        categoria = mapa_ext.get(ext, pasta_outros)
        pasta_destino = pasta_alvo / categoria
        caminho_destino = _gerar_caminho_unico(pasta_destino / item.name)

        if dry_run:
            print(f"[SIMULAÇÃO] {item.name} -> {categoria}/{caminho_destino.name}")
        else:
            pasta_destino.mkdir(exist_ok=True)
            shutil.move(str(item), str(caminho_destino))
            print(f"[MOVIDO] {item.name} -> {categoria}/{caminho_destino.name}")

        movimentos.append({
            "origem": str(item),
            "destino": str(caminho_destino),
        })

    if not dry_run and movimentos:
        _salvar_log(pasta_alvo, movimentos)

    return movimentos


def _salvar_log(pasta_alvo: Path, movimentos: list[dict]) -> None:
    log_path = pasta_alvo / LOG_FILENAME
    dados = {
        "timestamp": datetime.now().isoformat(),
        "movimentos": movimentos,
    }
    with log_path.open("w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)


def desfazer_organizacao(pasta_alvo: Path) -> int:
    log_path = pasta_alvo / LOG_FILENAME
    if not log_path.exists():
        print("Nenhum histórico de organização encontrado nessa pasta.")
        return 0

    with log_path.open("r", encoding="utf-8") as f:
        dados = json.load(f)

    revertidos = 0
    for mov in reversed(dados.get("movimentos", [])):
        origem = Path(mov["origem"])
        destino = Path(mov["destino"])

        if destino.exists():
            destino_final = _gerar_caminho_unico(origem)
            shutil.move(str(destino), str(destino_final))
            print(f"[REVERTIDO] {destino.name} -> {destino_final.name}")
            revertidos += 1

    # Remove pastas vazias criadas pelo organizador
    for mov in dados.get("movimentos", []):
        pasta_criada = Path(mov["destino"]).parent
        if pasta_criada != pasta_alvo and pasta_criada.exists():
            try:
                pasta_criada.rmdir()
            except OSError:
                pass  # Ainda contém arquivos; mantém a pasta

    log_path.unlink(missing_ok=True)
    return revertidos
