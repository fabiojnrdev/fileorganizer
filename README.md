# File Organizer

Organizador de arquivos em linha de comando (CLI) feito em Python puro. Ele separa os arquivos soltos de uma pasta em subcategorias por formato (PDF, Word, Músicas, Imagens, etc.) usando regras totalmente personalizáveis via `config.json`.

## Funcionalidades

- **Categorização configurável:** edite o `config.json` para definir suas próprias pastas e extensões.
- **Modo simulação (`--dry-run`):** visualize o que será movido antes de alterar qualquer arquivo.
- **Desfazer (`--undo`):** reverte a última organização usando o histórico salvo em `.organizer_log.json` e remove as pastas que ficarem vazias.
- **Proteção contra duplicados:** renomeia automaticamente para `arquivo (1).ext` em vez de sobrescrever.
- **Arquivos temporários ignorados:** pula downloads incompletos (`.crdownload`, `.part`, `.tmp`).
- **Sem dependências externas:** usa apenas bibliotecas padrão do Python.

## Antes e depois

```text
Downloads/                          Downloads/
├── curriculo.pdf                   ├── PDF/
├── trabalho.docx          --->     │   └── curriculo.pdf
├── musica.mp3                      ├── Documentos_Word/
└── foto.png                        │   └── trabalho.docx
                                    ├── Musicas/
                                    │   └── musica.mp3
                                    └── Imagens/
                                        └── foto.png
```

## Como usar

Requer **Python 3.10+**.

Clone o repositório e entre na pasta:

```bash
git clone [https://github.com/SEU_USUARIO/file-organizer.git](https://github.com/SEU_USUARIO/file-organizer.git)
cd file-organizer
```

### Windows (PowerShell)
```powershell
# 1. Simular antes de mover
py main.py "$HOME\Downloads" --dry-run

# 2. Organizar de verdade
py main.py "$HOME\Downloads"

# 3. Desfazer a última organização
py main.py "$HOME\Downloads" --undo
```

### Linux / macOS
```bash
# 1. Simular antes de mover
python3 main.py ~/Downloads --dry-run

# 2. Organizar de verdade
python3 main.py ~/Downloads

# 3. Desfazer a última organização
python3 main.py ~/Downloads --undo
```

### Usar um `config.json` personalizado
```bash
python3 main.py ~/Downloads --config ./meu_config.json
```

## Personalizando as categorias

Edite o arquivo `config.json`:

```json
{
  "categorias": {
    "PDF": [".pdf"],
    "Imagens": [".jpg", ".jpeg", ".png", ".webp"]
  },
  "extensoes_ignoradas": [".crdownload", ".part", ".tmp"],
  "pasta_outros": "Outros"
}
```

## Testes

Com o `pytest` instalado:

```bash
pytest
```

## Contribuindo

Contribuições são bem-vindas! Abra uma *issue* para sugerir melhorias ou envie um *pull request*.

Algumas ideias para evoluções futuras:
- Modo contínuo (`--watch`) para organizar arquivos assim que chegarem na pasta
- Subpastas por ano/mês
- Interface gráfica simples (GUI)
- Empacotamento como executável (`.exe`)

## Licença

Distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.
