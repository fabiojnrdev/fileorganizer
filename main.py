import argparse
from pathlib import Path

from organizer.core import desfazer_organizacao, organizar_pasta
from organizer.rules import carregar_config


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Organiza os arquivos de uma pasta em subcategorias por formato."
    )
    parser.add_argument(
        "pasta",
        type=Path,
        help="Caminho da pasta que você deseja organizar.",
    )
    parser.add_argument(
        "-c", "--config",
        type=Path,
        default=Path(__file__).parent / "config.json",
        help="Caminho para o arquivo config.json personalizado.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Apenas simula as mudanças sem mover nenhum arquivo.",
    )
    parser.add_argument(
        "--undo",
        action="store_true",
        help="Desfaz a última organização realizada nessa pasta.",
    )

    args = parser.parse_args()
    pasta_alvo = args.pasta.expanduser().resolve()

    if args.undo:
        total = desfazer_organizacao(pasta_alvo)
        print(f"\nConcluído: {total} arquivo(s) restaurado(s).")
        return

    config = carregar_config(args.config)
    movimentos = organizar_pasta(pasta_alvo, config, dry_run=args.dry_run)

    if args.dry_run:
        print(f"\nSimulação concluída: {len(movimentos)} arquivo(s) seriam movidos.")
    else:
        print(f"\nConcluído: {len(movimentos)} arquivo(s) organizado(s).")


if __name__ == "__main__":
    main()
